"""Redraws Fig. 5 and Fig. 9 of ECMX-D-26-03146 (revision 4) from the deposited data.
Run from the folder 'figures':  python make_figures.py   (needs openpyxl and matplotlib)"""
import csv, re
from collections import Counter
import openpyxl
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
BLUE, ORANGE = "#3B6EA5", "#D9822B"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False})

# ---- Fig. 5
wb = openpyxl.load_workbook("../ECMX-D-26-03146_R4_S2_Evidence_Matrix_2026-12-25.xlsx", data_only=True)
A = [r for r in wb["S2 Evidence matrix"].iter_rows(min_row=2, values_only=True) if r[2] == "A"]
assert len(A) == 75
fam = lambda r: "AI" if str(r[3]).startswith("AI") else "C"
yr = lambda r: int(re.search(r"\((\d{4})\)", r[1])[1])
bins = ["≤2020", "2021", "2022", "2023", "2024", "2025", "2026*"]
b = lambda y: "≤2020" if y <= 2020 else "2026*" if y == 2026 else str(y)
Y = Counter((b(yr(r)), fam(r)) for r in A)
T = Counter(str(r[6]) for r in A if fam(r) == "AI")
S = Counter((str(r[8]), fam(r)) for r in A)
print(Y, T, S)
fig, ax = plt.subplots(1, 3, figsize=(10.4, 4.9), gridspec_kw={"width_ratios": [1, 1.2, 1.15]})
a = ax[0]; c = [Y[(k, "C")] for k in bins]; i = [Y[(k, "AI")] for k in bins]
a.bar(bins, c, color=BLUE, label="Conventional"); a.bar(bins, i, bottom=c, color=ORANGE, label="AI-enabled")
for x, (p, q) in enumerate(zip(c, i)): a.text(x, p + q + .25, p + q, ha="center")
a.set_ylabel("Class A studies"); a.set_ylim(0, 21); a.set_yticks([0, 5, 10, 15, 20]); a.tick_params(axis="x", rotation=45); a.set_title("(a) Studies by year and family", loc="left", fontsize=10.5)
a = ax[1]; t = T.most_common(); wrap = lambda s: re.sub(r"(/ | or |unspecified |policy |Unsupervised )", lambda m: m[0].rstrip() + "\n" if m[0].strip() != "or" else "\nor ", s, count=1)
a.barh([wrap(k) for k, _ in t], [v for _, v in t], color=ORANGE); a.invert_yaxis()
for y, (_, v) in enumerate(t): a.text(v + .3, y, v, va="center")
a.set_xlim(0, 17.5); a.set_xlabel("AI-enabled studies (n = 37)"); a.set_title("(b) AI technique", loc="left", fontsize=10.5)
a = ax[2]; st = [("Simulation", "Simulation"), ("Test bench", "Test bench"), ("PiL", "PiL"), ("HIL", "HIL"), ("ViL", "ViL (dyno)"), ("Physical vehicle", "Physical vehicle")]
get = lambda key, f: sum(v for (s, g), v in S.items() if g == f and s.lower().startswith(key.lower()))
for y, (k, l) in enumerate(st):
    for off, f, col in ((-.19, "C", BLUE), (.19, "AI", ORANGE)):
        v = get(k, f); a.barh(y + off, v, .38, color=col); a.text(v + .5, y + off, v, va="center")
assert sum(get(k, f) for k, _ in st for f in ("C", "AI")) == 75
a.set_yticks(range(6), [l for _, l in st]); a.invert_yaxis(); a.set_xlim(0, 34); a.set_xlabel("Class A studies"); a.set_title("(c) Highest validation stage", loc="left", fontsize=10.5)
h, l = ax[0].get_legend_handles_labels(); fig.legend(h, l, loc="upper center", ncol=2, frameon=False)
fig.tight_layout(rect=(0, 0, 1, .94)); fig.savefig("Fig_5_R4.png", dpi=400); fig.savefig("Fig_5_R4.pdf"); plt.close(fig)

# ---- Fig. 9
D = list(csv.DictReader(open("../DP_ratio_cases.csv", encoding="utf-8")))
g = {}
for r in D: g.setdefault((r["study"], r["controller"]), []).append(r)
main = {k: v for k, v in g.items() if v[0]["in_range"] == "yes"}; sep = {k: v for k, v in g.items() if v[0]["in_range"] != "yes"}
short = {"Bounded load-following heuristic, minimum-hydrogen setting": "Bounded load following", "ECMS, minimum-hydrogen setting": "ECMS",
         "Charge-depleting/charge-sustaining rules": "CD–CS rules", "PMP with neural cycle recognition": "PMP, neural recogniser",
         "Multi-feature adaptive ECMS": "Adaptive ECMS", "Graph-agent hierarchical DRL": "Graph-agent hier. DRL", "RL-adapted hierarchical ECMS": "RL-adapted hier. ECMS",
         "Frequency separation with DQN": "Freq. separation, DQN", "Frequency separation with Q-learning": "Freq. separation, Q-learning"}
met = lambda m: "equivalent H₂" if m.startswith("Equiv") else "total economic cost" if "economic" in m else "total cost" if m.startswith("Total") else "H₂ mass"
fig, (a, z) = plt.subplots(2, 1, figsize=(8.6, 8.1), gridspec_kw={"height_ratios": [len(main), 2.6]})
def draw(a, G, lo, hi):
    for y, ((s, c), v) in enumerate(G.items()):
        x = [float(r["ratio_pct"]) for r in v]; ai = v[0]["family"] == "AI"; col = ORANGE if ai else BLUE
        author = v[0]["verification_record"].startswith("A")
        if len(x) > 1: a.plot([min(x), max(x)], [y, y], color=col, alpha=.45, lw=3, zorder=1)
        a.scatter(x, [y] * len(x), marker="s" if ai else "o", s=26, facecolor=col if author else "white", edgecolor=col, linewidth=1.5, zorder=2)
        lab = f"{x[0]:.1f}%" if len(x) == 1 else f"{min(x):.1f}–{max(x):.1f}%"
        lab += ", " + met(v[0]["metric"]) + (f", {len(x)} cases" if len(x) > 1 else "")
        if s == "[82]":
            a.scatter([sum(x) / 3], [y], marker="D", s=62, facecolor="none", edgecolor="black", linewidth=1.3, zorder=3); lab += " (◇ mean 97.8%)"
        a.text(1.02, y, lab, transform=a.get_yaxis_transform(), va="center", fontsize=8.5)
    a.set_yticks(range(len(G)), [f"{short.get(c, c)} {s}" for s, c in G]); a.set_ylim(len(G) - .4, -.6); a.set_xlim(lo, hi)
    a.axvline(100, ls="--", color="#888", lw=1.1)
draw(a, main, 74, 100.6); draw(z, sep, 0, 102.5)
a.set_title("(a) 24 cases from nine studies", loc="left", fontsize=10.5); z.set_title("(b) Reported separately: values conflict with the study's abstract", loc="left", fontsize=10.5)
z.set_xlabel("Controller result relative to own DP benchmark (%); DP = 100%, below 100% = worse than DP")
P = plt.Line2D
fig.legend([P([], [], marker="o", ls="", color=BLUE), P([], [], marker="s", ls="", color=ORANGE), P([], [], marker="o", ls="", color="#444"), P([], [], marker="o", ls="", markerfacecolor="white", color="#444")],
           ["Conventional", "AI-enabled", "Filled: author finding recorded", "Open: AI-read, accepted by an author"], loc="upper center", ncol=4, frameon=False, fontsize=8.5)
fig.tight_layout(rect=(0, 0, 1, .96)); fig.savefig("Fig_9_R4.png", dpi=400); fig.savefig("Fig_9_R4.pdf")
