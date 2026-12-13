"""Numerical checks of the formal result (Proposition 1 of the paper).

Writes results/proposition_checks.csv. Usage: uv run python experiments/02_proposition_checks.py

(a) Recognition probability depends on observability only through resolved variance X:
    Monte Carlo for several splits of the same X between two domains, against the formula.
(c) For a zero-mean option, f(u) is concave exactly on (u1, u2); the numerical turning
    points of f'' are compared with the closed form for several q.
(e) Value weighting: the curvature of E[V+ 1{recognized}] (value column) against that of the
    recognition probability f (reference column); they can differ in sign.
"""
import csv, os
import numpy as np
from scipy.stats import norm

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
for _sub in ('simulation', 'per_seed', 'interactions', 'channels', 'robustness'):
    os.makedirs(os.path.join(ROOT, "results", _sub), exist_ok=True)
OUT = os.path.join(ROOT, "results", "proposition_checks.csv")


def p_formula(mu, S, X, q):
    """P(|M| >= kappa sqrt(S - X)) for M ~ N(mu, X): probability the option is recognized."""
    k = norm.ppf(q)
    b = k * np.sqrt(S - X)
    sx = np.sqrt(X)
    return 1 - (norm.cdf((b - mu) / sx) - norm.cdf((-b - mu) / sx))


def p_monte_carlo(mu, s, x_shares, q, n, rng):
    """Two Gaussian states with prior sd s each; domain d resolves variance x_d."""
    theta = rng.normal(0, s, (n, 2))
    post_mean = np.zeros(n)
    post_var = 0.0
    for d, xd in enumerate(x_shares):
        w = xd / s ** 2                                  # share of prior variance resolved
        if w <= 0:
            post_var += s ** 2
            continue
        tau = w / ((1 - w) * s ** 2)                     # signal precision giving that share
        y = theta[:, d] + rng.standard_normal(n) / np.sqrt(tau)
        prec = 1 / s ** 2 + tau
        post_mean += tau * y / prec
        post_var += 1 / prec
    m = mu + post_mean                                   # posterior mean of V = mu + theta_1 + theta_2
    p = norm.cdf(m / np.sqrt(post_var))
    return float(((p >= q) | (p <= 1 - q)).mean())


def turning_points(q):
    k2 = norm.ppf(q) ** 2
    disc = (1 - k2) * (9 - k2)
    if k2 >= 1:
        return None, None
    r = np.sqrt(disc)
    return (k2 + 3 - r) / 8, (k2 + 3 + r) / 8


def numeric_turning_points(q, m=200001):
    u = np.linspace(1e-4, 1 - 1e-4, m)
    f = 2 * norm.cdf(-norm.ppf(q) * np.sqrt((1 - u) / u))
    f2 = np.gradient(np.gradient(f, u), u)
    s = np.sign(f2)
    idx = np.where(np.diff(s) != 0)[0]
    idx = idx[(u[idx] > 0.01) & (u[idx] < 0.99)]        # ignore edge noise of finite differences
    # Where f'' is nearly flat its sign can flip several times within a few grid steps from rounding
    # noise alone, and how often differs between platforms. Crossings closer than 0.001 are one point.
    pts = []
    for i in idx:
        if not pts or u[i] - pts[-1] >= 1e-3:
            pts.append(float(u[i]))
    return pts


def h_value_weighted(X, q, Om=1.0):
    """E[V+ 1{recognized}] for mu = 0: an option's contribution to value-weighted R."""
    from scipy.integrate import quad
    k = norm.ppf(q); s = np.sqrt(Om - X); b = k * s; sx = np.sqrt(X)
    g = lambda m: (m * norm.cdf(m / s) + s * norm.pdf(m / s)) * norm.pdf(m / sx) / sx
    return quad(g, b, np.inf)[0] + quad(g, -np.inf, -b)[0]


def second_diff(F, X, q, e=1e-3):
    return (F(X + e, q) - 2 * F(X, q) + F(X - e, q)) / e ** 2


def main():
    rng = np.random.default_rng(2027)
    rows = []
    s, mu, q, X = np.sqrt(0.5), 0.0, 0.8, 0.3           # S = 1 (two states of variance 0.5)
    S = 2 * s ** 2
    for split in ((0.3, 0.0), (0.15, 0.15), (0.2, 0.1)):
        rows.append({"check": "a_split", "detail": f"x=({split[0]},{split[1]}), S={S:g}, q={q}",
                     "value": p_monte_carlo(mu, s, split, q, 400000, rng),
                     "reference": float(p_formula(mu, S, X, q))})
    for qq in (0.6, 0.7, 0.8, 0.841, 0.85, 0.9):
        u1, u2 = turning_points(qq)
        num = numeric_turning_points(qq)
        rows.append({"check": "c_turning_points", "detail": f"q={qq}",
                     "value": ";".join(f"{x:.4f}" for x in num) or "none",
                     "reference": "none" if u1 is None else f"{u1:.4f};{u2:.4f}"})
    f_mu0 = lambda X, qq: float(p_formula(0.0, 1.0, X, qq))
    for qq, XX in ((0.9, 0.7), (0.9, 0.3)):
        rows.append({"check": "e_value_weighted_curvature", "detail": f"mu=0, Omega=1, q={qq}, X={XX}",
                     "value": round(second_diff(h_value_weighted, XX, qq), 4),
                     "reference": round(second_diff(f_mu0, XX, qq), 4)})
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["check", "detail", "value", "reference"])
        w.writeheader(); w.writerows(rows)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
