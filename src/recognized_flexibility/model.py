"""Recognition of logistics network options under noisy observation.

Stylized model for the INCOM 2027 paper. An option is recognized when the holder of
decision rights can state its exercise condition with confidence q: the posterior
probability that its value is positive is at least q or at most 1 - q. Recognition is
computed from Bayesian updating; joint requirement of observations is not assumed.

Units: fractions of a part's annual import value. All parameters are stylized.
"""
import numpy as np
from scipy.stats import norm

W_MAX = 1 - 1e-12


def resolved_share(o, form="linear"):
    """Share w of a state's prior variance resolved at observability o in [0, 1]."""
    o = np.clip(np.asarray(o, float), 0.0, 1.0)
    if form == "linear":
        w = o                      # posterior variance s^2 (1 - o)
    elif form == "concave":
        w = 1 - (1 - o) ** 2       # early observation resolves most
    elif form == "convex":
        w = o ** 2                 # early observation resolves little
    else:
        raise ValueError(form)
    return np.minimum(w, W_MAX)


def precision(w, sd):
    """Signal precision that resolves share w of a prior with standard deviation sd."""
    return w / ((1 - w) * sd ** 2)


def posterior(theta, mean, sd, signals):
    """Gaussian posterior of a state from independent Gaussian signals.

    signals: list of (w, z) pairs; w is the share resolved by that signal alone
    (0 = no signal), z the standard-normal noise draw (common random numbers).
    Returns posterior mean and variance arrays.
    """
    p0 = 1.0 / sd ** 2
    num = p0 * mean
    den = p0
    for w, z in signals:
        tau = precision(w, sd)
        if np.all(tau == 0):
            continue
        y = theta + np.where(tau > 0, z / np.sqrt(np.where(tau > 0, tau, 1.0)), 0.0)
        num = num + tau * y
        den = den + tau
    return num / den, 1.0 / den


def prob_positive_gaussian(m, v):
    """P(X > 0) for X ~ N(m, v); handles v = 0."""
    s = np.sqrt(v)
    with np.errstate(divide="ignore", invalid="ignore"):
        out = norm.cdf(np.where(s > 0, m / np.where(s > 0, s, 1.0), np.sign(m) * np.inf))
    return out


def draw(cfg, rng, scale=1.0):
    """Draw true states, known parameters and signal noise for every option."""
    d = {}
    sc = cfg["sourcing"]; n = sc["n"]
    d["src"] = {
        "K": rng.uniform(*sc["switch_cost_uniform"], n),
        **{k: rng.normal(sc[k]["mean"], sc[k]["sd"] * scale, n) for k in ("S", "U", "L", "F")},
        **{"z" + k: rng.standard_normal(n) for k in ("S", "U", "L", "F", "C")},
    }
    la = cfg["lane"]; n = la["n"]
    d["lane"] = {
        "g": rng.uniform(*la["gain_uniform"], n),
        **{k: rng.normal(la[k]["mean"], la[k]["sd"] * scale, n) for k in ("L", "F")},
        **{"z" + k: rng.standard_normal(n) for k in ("L", "F")},
    }
    fl = cfg["flow"]; n = fl["n"]
    d["flow"] = {
        "h": rng.uniform(*fl["gain_uniform"], n),
        **{k: rng.normal(fl[k]["mean"], fl[k]["sd"] * scale, n) for k in ("I1", "I2")},
        **{"z" + k: rng.standard_normal(n) for k in ("I1", "I2")},
    }
    return d


def evaluate(cfg, d, obs, channels="integrated", q=None, form="linear", t_cn=None, scale=1.0, proc_signals=None):
    """Recognition, exercise and value for each option type.

    obs: dict of observability by domain S, U, L, F, I and certificate C.
    channels: 'integrated' (every rights holder receives all signals of its option's
    dependency set) or 'partitioned' (each holder receives only its own domain's
    signals; procurement also receives suppliers' certificates).
    proc_signals (added 9 Dec 2026): if given, the set of other domains among U, L, F whose
    signals reach procurement, overriding `channels` for sourcing switches only; lane and flow options
    then follow `channels`. Default None leaves every existing result unchanged.
    """
    q = cfg["q"] if q is None else q
    tr = cfg["tariff"]
    t_cn = tr["t_cn"] if t_cn is None else t_cn
    t_mx, r = tr["t_mx_nonqualifying"], tr["rvc_threshold"]
    part = channels == "partitioned"
    w = {k: resolved_share(obs.get(k, 0.0), form) for k in ("S", "U", "L", "F", "I", "C")}
    out = {}

    # Sourcing switch (rights: procurement). v = t_cn - K - S - L - F - t_mx * 1{U < r}
    s, sc = d["src"], cfg["sourcing"]
    mS, vS = posterior(s["S"], sc["S"]["mean"], sc["S"]["sd"] * scale, [(w["S"], s["zS"])])
    if proc_signals is None:
        sig = lambda k: [] if part else [(w[k], s["z" + k])]
    else:
        sig = lambda k: [(w[k], s["z" + k])] if k in proc_signals else []
    mL, vL = posterior(s["L"], sc["L"]["mean"], sc["L"]["sd"] * scale, sig("L"))
    mF, vF = posterior(s["F"], sc["F"]["mean"], sc["F"]["sd"] * scale, sig("F"))
    mU, vU = posterior(s["U"], sc["U"]["mean"], sc["U"]["sd"] * scale,
                       sig("U") + [(w["C"], s["zC"])])
    pi = 1 - prob_positive_gaussian(mU - r, vU)          # P(U < r | info): non-qualifying
    a = t_cn - s["K"]
    mR, vR = mS + mL + mF, vS + vL + vF
    p_pos = pi * prob_positive_gaussian(a - t_mx - mR, vR) + (1 - pi) * prob_positive_gaussian(a - mR, vR)
    v_true = a - (s["S"] + s["L"] + s["F"]) - t_mx * (s["U"] < r)
    out["sourcing"] = (v_true, p_pos)

    # Lane or port change (rights: logistics). v = g - L - F
    l, la = d["lane"], cfg["lane"]
    mL2, vL2 = posterior(l["L"], la["L"]["mean"], la["L"]["sd"] * scale, [(w["L"], l["zL"])])
    mF2, vF2 = posterior(l["F"], la["F"]["mean"], la["F"]["sd"] * scale,
                         [] if part else [(w["F"], l["zF"])])
    p_pos = prob_positive_gaussian(l["g"] - mL2 - mF2, vL2 + vF2)
    out["lane"] = (l["g"] - l["L"] - l["F"], p_pos)

    # Frontloading or bonded storage (rights: planning, which observes both states). v = h - I1 - I2
    f, fl = d["flow"], cfg["flow"]
    m1, v1 = posterior(f["I1"], fl["I1"]["mean"], fl["I1"]["sd"] * scale, [(w["I"], f["zI1"])])
    m2, v2 = posterior(f["I2"], fl["I2"]["mean"], fl["I2"]["sd"] * scale, [(w["I"], f["zI2"])])
    p_pos = prob_positive_gaussian(f["h"] - m1 - m2, v1 + v2)
    out["flow"] = (f["h"] - f["I1"] - f["I2"], p_pos)

    res = {}
    for k, (v, p) in out.items():
        rec = (p >= q) | (p <= 1 - q)
        ex = p >= q
        vplus = np.maximum(v, 0.0)
        res[k] = {
            "R": float((vplus * rec).sum() / vplus.sum()),      # value-weighted recognized share
            "rec_rate": float(rec.mean()),
            "value_full": float(vplus.sum()),                    # full-information value
            "value_realized": float((v * ex).sum()),
            "regret": float(vplus.sum() - (v * ex).sum()),
            "exercised_value": float((v * ex).sum()),
            # Correctly recognized value (added 9 Dec 2026): profitable value confidently
            # judged profitable, i.e. recognized and exercised.
            "R_correct": float((vplus * ex).sum() / vplus.sum()),
        }
    tot_full = sum(x["value_full"] for x in res.values())
    res["all"] = {
        "R": sum(res[k]["R"] * res[k]["value_full"] for k in out) / tot_full,
        "regret_share": sum(res[k]["regret"] for k in out) / tot_full,
        "flow_share_of_exercised": res["flow"]["exercised_value"] / max(sum(res[k]["exercised_value"] for k in out), 1e-12),
    }
    return res
