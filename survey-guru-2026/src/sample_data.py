"""Data CONTOH (rekaan) untuk contoh hasil M2/M5: Peperiksaan Pertengahan Tahun (PPT) Sejarah Tingkatan 2, 3 kelas.
Tiada data murid sebenar. Jana statistik + graf SVG ke build/sample/."""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

OUT = Path(__file__).resolve().parent.parent / "build" / "sample"
OUT.mkdir(parents=True, exist_ok=True)
for f in font_manager.findSystemFonts():
    if "Inter" in f:
        font_manager.fontManager.addfont(f)
plt.rcParams.update({
    "font.family": "Inter", "font.size": 12, "svg.fonttype": "path",
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "axes.edgecolor": "#C9C4B8", "xtick.color": "#1C1A17", "ytick.color": "#6B665C",
})
INK, MUTED = "#1C1A17", "#6B665C"
GOLD, GOLD_D, GOLD_L, GREY, GREY_L = "#D9A21B", "#9A6F07", "#EBCB7A", "#B9B3A6", "#DDD8CC"

rng = np.random.default_rng(2026)
KELAS = [("2 Arif", 34, 66, 9), ("2 Bestari", 33, 57, 11), ("2 Cemerlang", 31, 47, 13)]
TOV = {"2 Arif": 61.2, "2 Bestari": 52.4, "2 Cemerlang": 44.9}
OTR = {"2 Arif": 65.0, "2 Bestari": 57.0, "2 Cemerlang": 50.0}
ETR = {"2 Arif": 70.0, "2 Bestari": 62.0, "2 Cemerlang": 55.0}

def gred(m):
    return "A" if m >= 80 else "B" if m >= 65 else "C" if m >= 50 else "D" if m >= 40 else "E"

stats, allm = {}, []
demo_dir = Path(__file__).resolve().parent.parent / "demo"; demo_dir.mkdir(exist_ok=True)
rows = []
for k, n, mu, sd in KELAS:
    m = np.clip(np.round(rng.normal(mu, sd, n)), 12, 98).astype(int)
    allm += list(m)
    code = k.split()[1][0]
    rows += [(f"2{code}-{i+1:02d}", k, int(v)) for i, v in enumerate(m)]
    g = {x: 0 for x in "ABCDE"}
    for v in m: g[gred(v)] += 1
    stats[k] = dict(n=int(n), purata=round(float(m.mean()), 1), lulus=round(100 * (m >= 40).mean()),
                    gred=g, tov=TOV[k], otr=OTR[k], etr=ETR[k], bimbingan=int((m < 40).sum()))
allm = np.array(allm)
with open(demo_dir / "data-contoh-markah-PPT-Sejarah-T2.csv", "w") as fh:
    fh.write("id_murid,kelas,markah\n")
    for r in rows: fh.write(",".join(map(str, r)) + "\n")
G = {x: 0 for x in "ABCDE"}
for v in allm: G[gred(v)] += 1
tot = dict(n=len(allm), purata=round(float(allm.mean()), 1), lulus=round(100 * (allm >= 40).mean()),
           gred=G, A_pct=round(100 * G["A"] / len(allm)), bimbingan=int((allm < 40).sum()),
           tov=round(sum(TOV[k] * s["n"] for k, s in stats.items()) / len(allm), 1))
TOPIK = [("Kesultanan Melayu Melaka: pembukaan", 78), ("Sistem pentadbiran Melaka", 71),
         ("Kerajaan Johor-Riau", 66), ("Kerajaan Alam Melayu lain", 63),
         ("Hubungan luar & perdagangan", 58), ("Faktor kegemilangan Melaka", 41)]
json.dump(dict(kelas=stats, jumlah=tot, topik=TOPIK), open(OUT / "stats.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(dict(kelas=stats, jumlah=tot), indent=1))

# 1. Purata kelas: TOV vs OTR vs keputusan (AR)
fig, ax = plt.subplots(figsize=(5.6, 2.9))
x = np.arange(3); w = 0.26
names = [k for k, *_ in KELAS]
series = [("TOV", [TOV[k] for k in names], GREY_L, None), ("OTR (sasaran)", [OTR[k] for k in names], "white", GOLD),
          ("Keputusan PPT", [stats[k]["purata"] for k in names], GOLD, None)]
for i, (lab, vals, c, ec) in enumerate(series):
    bars = ax.bar(x + (i - 1) * w, vals, w * 0.9, color=c, edgecolor=ec or "white", linewidth=1.6 if ec else 0, label=lab)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.2, f"{v:.0f}" if lab != "Keputusan PPT" else f"{v:.1f}",
                ha="center", fontsize=10.5, color=INK, fontweight="bold" if lab == "Keputusan PPT" else "normal")
ax.set_xticks(x, names); ax.tick_params(axis="x", length=0, labelsize=12)
ax.set_ylim(0, 85); ax.yaxis.set_visible(False)
ax.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(.5, 1.13), fontsize=10.5, handlelength=1.2)
fig.tight_layout(); fig.savefig(OUT / "purata.svg", transparent=True); plt.close(fig)

# 2. Taburan gred keseluruhan
fig, ax = plt.subplots(figsize=(3.6, 2.9))
vals = [G[x] for x in "ABCDE"]
cols = [GOLD_D, GOLD, GOLD_L, GREY_L, "#5B544A"]
bars = ax.bar(list("ABCDE"), vals, 0.66, color=cols)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.6, f"{v}", ha="center", fontsize=11.5, fontweight="bold", color=INK)
ax.set_xticks(range(5), [f"{g}\n{round(100*G[g]/len(allm))}%" for g in "ABCDE"])
ax.set_ylim(0, max(vals) * 1.18); ax.yaxis.set_visible(False); ax.tick_params(axis="x", length=0, labelsize=11, pad=4)
ax.spines["bottom"].set_position(("data", 0))
fig.tight_layout(); fig.savefig(OUT / "gred.svg", transparent=True); plt.close(fig)

# 3. Analisis item mengikut topik
fig, ax = plt.subplots(figsize=(4.9, 2.75))
labs = [a for a, _ in TOPIK][::-1]; v = [b for _, b in TOPIK][::-1]
cols = [GOLD_D if b < 50 else GREY_L if b >= 60 else GOLD_L for b in v]
bars = ax.barh(labs, v, 0.62, color=cols)
ax.axvline(60, color=MUTED, lw=1, ls=(0, (3, 3))); ax.text(60.8, 5.5, "sasaran 60%", fontsize=8.5, color=MUTED, va="center")
for b, val in zip(bars, v):
    ax.text(val + 1.2, b.get_y() + b.get_height() / 2, f"{val}%", va="center", fontsize=10.5, fontweight="bold", color=INK)
ax.set_xlim(0, 100); ax.xaxis.set_visible(False); ax.tick_params(axis="y", length=0, labelsize=9.5, colors=INK)
fig.tight_layout(); fig.savefig(OUT / "topik.svg", transparent=True); plt.close(fig)

# 4. Donut lulus (infografik) -- dark background version
fig, ax = plt.subplots(figsize=(3, 3))
ax.pie([tot["lulus"], 100 - tot["lulus"]], colors=[GOLD, "#3A352B"], startangle=90, counterclock=False,
       wedgeprops=dict(width=0.22, edgecolor="none"))
ax.set(aspect="equal"); fig.tight_layout(pad=0); fig.savefig(OUT / "donut.svg", transparent=True); plt.close(fig)
