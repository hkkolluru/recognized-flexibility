"""Figure 1 of the paper from results/*.csv.

Panel (a): where complementarity appears (E7): corner interaction x 100, with each cell's rounded estimate printed.
Panels (b)-(c): recognized flexibility (sourcing and flow options) against an equal-weight visibility index and
against R predicted by additive weights fitted on the other half (E4). The same held-out profiles with equal-weight
scores of 0.48-0.52 are drawn dark in both panels; (c) has a dashed y = x line and matching axis limits.
Revised 9 December 2026 for legibility; the data, split and fits are unchanged.
Usage: uv run python experiments/06_figure1.py  ->  figures/figure1.pdf and figure1.png
"""
import csv, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RES, FIG = os.path.join(ROOT, "results"), os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
BLUE, RED, MID, TEXT, TEXT2, GRID = "#257de0", "#ec4647", "#efefef", "#191919", "#666666", "#d9d9d9"
LIGHT, DARK = "#9cc3f0", "#0b2f6b"   # other held-out profiles; band profiles
DIV = LinearSegmentedColormap.from_list("div", [RED, MID, BLUE])
plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "Times", "DejaVu Serif"], "mathtext.fontset": "stix",
    "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "axes.edgecolor": TEXT2, "axes.labelcolor": TEXT, "xtick.color": TEXT2, "ytick.color": TEXT2,
    "axes.linewidth": 0.6, "pdf.fonttype": 42,
})
rows = lambda n: list(csv.DictReader(open(os.path.join(RES, n))))

# (a) condition map: identical matrix to model/figures.py
e7 = rows("simulation/e7_condition_map.csv")
ts = sorted({float(r["t_cn"]) for r in e7}); qs = sorted({float(r["q"]) for r in e7})
M = np.zeros((len(qs), len(ts)))
for r in e7:
    M[qs.index(float(r["q"])), ts.index(float(r["t_cn"]))] = float(r["mean_cross_diff"]) * 1e4
lim = np.abs(M).max()

# (b)-(c): identical split, fits and R^2 to model/figures.py
e4 = rows("simulation/e4_index_profiles.csv")
P = np.array([[float(r[k]) for k in ("S", "U", "L", "F", "I")] for r in e4])
A = np.array([float(r["additive_index"]) for r in e4]); R = np.array([float(r["R"]) for r in e4])
half = len(R) // 2
beta, *_ = np.linalg.lstsq(np.column_stack([np.ones(half), P[:half]]), R[:half], rcond=None)
Wt = np.column_stack([np.ones(len(R) - half), P[half:]]) @ beta
r2 = lambda pred, y: 1 - ((y - pred) ** 2).sum() / ((y - y.mean()) ** 2).sum()
r2_eq = r2(np.polyval(np.polyfit(A[:half], R[:half], 1), A[half:]), R[half:]); r2_w = r2(Wt, R[half:])
Ah, Rh = A[half:], R[half:]
lo, hi = 0.48, 0.52
band = (Ah >= lo) & (Ah <= hi)
vmin, vmax = min(Rh.min(), Wt.min()), max(Rh.max(), Wt.max())
L0, L1 = np.floor(vmin * 20) / 20, np.ceil(vmax * 20) / 20          # nearest 0.05 outside the data
assert L0 <= vmin and L1 >= vmax

fig = plt.figure(figsize=(7.0, 2.35))
outer = fig.add_gridspec(1, 2, width_ratios=[1.3, 2.0], wspace=0.30, left=0.07, right=0.985, bottom=0.2, top=0.9)
inner = outer[1].subgridspec(1, 2, wspace=0.12)

ax = fig.add_subplot(outer[0])
im = ax.imshow(M, origin="lower", aspect="auto", cmap=DIV, norm=TwoSlopeNorm(0, -lim, lim),
               extent=[-0.5, len(ts) - 0.5, -0.5, len(qs) - 0.5])
labels = {}
for i in range(len(qs)):
    for j in range(len(ts)):
        v = int(round(M[i, j]))
        s = "0" if v == 0 else (f"+{v}" if v > 0 else f"−{-v}")
        labels[(qs[i], ts[j])] = (M[i, j], s)
        ax.text(j, i, s, ha="center", va="center", fontsize=5.5,
                color="white" if M[i, j] > 0.55 * lim else TEXT)
ax.set_xticks(range(len(ts))); ax.set_xticklabels([f"{t:.2f}".rstrip("0").rstrip(".") if t != 1.0 else "1.0" for t in ts])
ax.set_yticks(range(len(qs))); ax.set_yticklabels([f"{q:g}" for q in qs])
ax.set_xlabel("Tariff on current source, $t$"); ax.set_ylabel("Confidence standard, $q$")
ax.set_title("(a) Origin × lane observability", fontsize=8, loc="left", color=TEXT)
for s in ax.spines.values(): s.set_visible(False)
ax.tick_params(length=0)
cb = fig.colorbar(im, ax=ax, fraction=0.06, pad=0.03)
cb.set_label("Corner interaction × 100", fontsize=7)
cb.ax.tick_params(labelsize=6.5, length=2); cb.outline.set_visible(False)


def panel(axx, x, xlabel, title, r2v):
    axx.scatter(x[~band], Rh[~band], s=4, color=LIGHT, alpha=0.7, linewidths=0, rasterized=True, zorder=2)
    axx.scatter(x[band], Rh[band], s=5, color=DARK, alpha=0.9, linewidths=0, rasterized=True, zorder=3)
    axx.set_xlabel(xlabel); axx.set_title(title, fontsize=8, loc="left", color=TEXT)
    axx.set_ylim(L0, L1); axx.grid(True, color=GRID, linewidth=0.4); axx.set_axisbelow(True)
    for s in ("top", "right"): axx.spines[s].set_visible(False)
    axx.text(0.97, 0.05, f"held-out $R^2$ = {r2v:.3f}", transform=axx.transAxes, ha="right", fontsize=7, color=TEXT)


ax2 = fig.add_subplot(inner[0])
ax2.axvspan(lo, hi, color=GRID, alpha=0.6, linewidth=0, zorder=1)
panel(ax2, Ah, "Equal-weight visibility index", "(b) Equal weights", r2_eq)
ax2.set_ylabel("Recognized flexibility, $R$")
ax3 = fig.add_subplot(inner[1], sharey=ax2)
ax3.plot([L0, L1], [L0, L1], ls=(0, (3, 2)), lw=0.6, color=TEXT2, zorder=1)
panel(ax3, Wt, "Predicted $R$", "(c) Fitted additive weights", r2_w)
ax3.set_xlim(L0, L1)
plt.setp(ax3.get_yticklabels(), visible=False)

for ext in ("pdf", "png"):
    fig.savefig(os.path.join(FIG, f"figure1.{ext}"), dpi=300)
near0 = sorted((k, round(v, 2), s) for k, (v, s) in labels.items() if abs(v) < 1.5)
print(f"R2 b = {r2_eq:.3f}, c = {r2_w:.3f}; band profiles held out = {band.sum()}; "
      f"observed R {Rh.min():.3f}-{Rh.max():.3f}, predicted {Wt.min():.3f}-{Wt.max():.3f}; limits {L0:.2f}-{L1:.2f}")
print("cells with |value| < 1.5 (q, t), value, label:", near0)
print("negative cells:", sorted((k, round(v, 2), s) for k, (v, s) in labels.items() if v < 0))
