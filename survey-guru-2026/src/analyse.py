"""Kira statistik + jana graf SVG untuk laporan survey."""
import json, sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

sys.path.insert(0, str(Path(__file__).parent))
from data import ROWS, B, F, H

OUT = Path(__file__).resolve().parent.parent / "build" / "charts"
OUT.mkdir(parents=True, exist_ok=True)
N = len(ROWS)

for f in font_manager.findSystemFonts():
    if "Inter" in f:
        font_manager.fontManager.addfont(f)
plt.rcParams.update({
    "font.family": "Inter", "font.size": 13, "svg.fonttype": "path",
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "axes.edgecolor": "#C9C4B8", "xtick.color": "#6B665C", "ytick.color": "#1C1A17",
})
INK, MUTED = "#1C1A17", "#6B665C"
GOLD, GOLD_D, GOLD_L, GREY = "#D9A21B", "#9A6F07", "#EBCB7A", "#B9B3A6"


def pct(x):
    return round(100 * x / N)


def count(key, multi=False):
    c = Counter()
    for r in ROWS:
        v = r[key]
        if multi:
            c.update(v)
        else:
            c[v] += 1
    return c


def hbar(name, items, highlight=1, width=7.2, xmax=None, unit="orang"):
    """items: list of (label, value) dah tersusun. highlight = bil bar teratas warna emas."""
    labels = [a for a, _ in items][::-1]
    vals = [b for _, b in items][::-1]
    h = 0.48 * len(items) + 0.5
    fig, ax = plt.subplots(figsize=(width, h))
    n = len(items)
    colors = [GOLD if i >= n - highlight else GREY for i in range(n)]
    bars = ax.barh(labels, vals, color=colors, height=0.62, edgecolor="white", linewidth=2)
    top = xmax or max(vals) * 1.22
    ax.set_xlim(0, top)
    ax.xaxis.set_visible(False)
    ax.tick_params(axis="y", length=0, pad=8)
    for b, v in zip(bars, vals):
        ax.text(b.get_width() + top * 0.012, b.get_y() + b.get_height() / 2,
                f"{v}  ({pct(v)}%)", va="center", ha="left", color=INK, fontsize=12.5,
                fontweight="semibold")
    fig.tight_layout()
    fig.savefig(OUT / f"{name}.svg", transparent=True)
    plt.close(fig)


def donut(name, items, colors, center_top, center_bottom):
    fig, ax = plt.subplots(figsize=(4.2, 4.2))
    vals = [v for _, v in items]
    ax.pie(vals, colors=colors, startangle=90, counterclock=False,
           wedgeprops=dict(width=0.32, edgecolor="white", linewidth=3))
    ax.text(0, 0.1, center_top, ha="center", va="center", fontsize=34, fontweight="bold", color=INK)
    ax.text(0, -0.22, center_bottom, ha="center", va="center", fontsize=12, color=MUTED)
    ax.set(aspect="equal")
    fig.tight_layout(pad=0.2)
    fig.savefig(OUT / f"{name}.svg", transparent=True)
    plt.close(fig)


def stacked(name, items, colors, width=9.5):
    """Satu bar mendatar 100% dengan label terus."""
    fig, ax = plt.subplots(figsize=(width, 1.25))
    left = 0
    for (lab, v), c in zip(items, colors):
        ax.barh([0], [v], left=left, color=c, height=0.7, edgecolor="white", linewidth=3)
        if v / N > 0.07:
            ax.text(left + v / 2, 0, f"{pct(v)}%", ha="center", va="center",
                    fontsize=15, fontweight="bold", color=INK)
        left += v
    ax.set_xlim(0, N)
    ax.axis("off")
    fig.tight_layout(pad=0.1)
    fig.savefig(OUT / f"{name}.svg", transparent=True)
    plt.close(fig)


S = {"n": N}

# --- Profil
S["level"] = count("level")
S["negeri"] = count("negeri")
S["subjek"] = count("subjek")
S["pengalaman"] = count("pengalaman")
SUBJ = {"PI": "Pend. Islam / Al-Quran / Syariah"}
hbar("profil_subjek", [(SUBJ.get(k, k), v) for k, v in count("subjek").most_common()], highlight=1, width=7)
exp_order = ["<5", "5-10", "11-20", ">20"]
exp_lbl = {"<5": "Kurang 5 thn", "5-10": "5–10 thn", "11-20": "11–20 thn", ">20": "Lebih 20 thn"}
ce = count("pengalaman")
hbar("profil_pengalaman", [(exp_lbl[k], ce[k]) for k in exp_order][::-1], highlight=0, width=6)

# --- Beban
cb = count("beban", multi=True)
S["beban"] = {B[k]: v for k, v in cb.most_common()}
hbar("beban", [(B[k], v) for k, v in cb.most_common() if k != "LAIN"], highlight=3, width=8.4)
cj = count("jam")
jam_order = ["<5", "5-10", "11-20", ">20"]
jam_lbl = {"<5": "Kurang 5 jam", "5-10": "5–10 jam", "11-20": "11–20 jam", ">20": "Lebih 20 jam"}
S["jam"] = {jam_lbl[k]: cj[k] for k in jam_order}
fig, ax = plt.subplots(figsize=(6.4, 3.6))
vals = [cj[k] for k in jam_order]
bars = ax.bar([jam_lbl[k] for k in jam_order], vals, color=[GREY, GOLD, GOLD, GOLD], width=0.6,
              edgecolor="white", linewidth=2)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.4, f"{v} ({pct(v)}%)", ha="center",
            fontsize=12.5, fontweight="semibold", color=INK)
ax.yaxis.set_visible(False); ax.spines["bottom"].set_visible(True)
ax.tick_params(axis="x", length=0, colors=INK)
ax.set_ylim(0, max(vals) * 1.25)
fig.tight_layout(); fig.savefig(OUT / "jam.svg", transparent=True); plt.close(fig)

# --- Penggunaan AI
cg = count("guna")
g_order = ["Setiap minggu", "Kadang-kadang", "Sekali dua", "Tidak pernah"]
S["guna"] = {k: cg[k] for k in g_order}
stacked("guna", [(k, cg[k]) for k in g_order], [GOLD, GOLD_L, "#D8D2C4", "#ECE8DF"])
ca = count("alat", multi=True)
S["alat"] = dict(ca.most_common())
hbar("alat", ca.most_common(), highlight=2, width=4.6)
cy = count("yakin")
S["yakin"] = {str(k): cy[k] for k in range(1, 6)}
S["yakin_purata"] = round(sum(r["yakin"] for r in ROWS) / N, 2)
fig, ax = plt.subplots(figsize=(5.6, 3.4))
vals = [cy[k] for k in range(1, 6)]
bars = ax.bar([str(k) for k in range(1, 6)], vals, color=[GREY, GREY, GOLD_L, GOLD, GOLD_D],
              width=0.62, edgecolor="white", linewidth=2)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.3, str(v), ha="center", fontsize=13,
            fontweight="semibold", color=INK)
ax.yaxis.set_visible(False); ax.spines["bottom"].set_visible(True)
ax.tick_params(axis="x", length=0, colors=INK)
ax.set_xlabel("1 = tidak yakin    →    5 = sangat yakin", color=MUTED, fontsize=11.5)
ax.set_ylim(0, max(vals) * 1.25)
fig.tight_layout(); fig.savefig(OUT / "yakin.svg", transparent=True); plt.close(fig)
S["tahu"] = count("tahu")

# --- Minat & bayar
cs = count("sertai")
S["sertai"] = {k: cs[k] for k in ["Ya", "Mungkin", "Tidak"]}
donut("sertai", [(k, cs[k]) for k in ["Ya", "Mungkin", "Tidak"]], [GOLD, GOLD_L, "#D8D2C4"],
      f"{pct(cs['Ya'] + cs['Mungkin'])}%", "berminat sertai")
cl = count("langgan")
S["langgan"] = {k: cl[k] for k in ["Ya", "Mungkin", "Tidak"]}
stacked("langgan", [(k, cl[k]) for k in ["Ya", "Mungkin", "Tidak"]], [GOLD, GOLD_L, "#D8D2C4"])
cp = count("bayar")
p_order = ["RM0", "<RM40", "RM40-80", "RM81-100"]
p_lbl = {"RM0": "RM0 (percuma)", "<RM40": "Bawah RM40", "RM40-80": "RM40–80", "RM81-100": "RM81–100"}
S["bayar"] = {p_lbl[k]: cp[k] for k in p_order}
fig, ax = plt.subplots(figsize=(6.4, 3.6))
vals = [cp[k] for k in p_order]
bars = ax.bar([p_lbl[k] for k in p_order], vals, color=[GREY, GOLD, GOLD, GOLD_D], width=0.6,
              edgecolor="white", linewidth=2)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.3, f"{v} ({pct(v)}%)", ha="center",
            fontsize=12.5, fontweight="semibold", color=INK)
ax.yaxis.set_visible(False); ax.spines["bottom"].set_visible(True)
ax.tick_params(axis="x", length=0, colors=INK)
ax.set_ylim(0, max(vals) * 1.25)
fig.tight_layout(); fig.savefig(OUT / "bayar.svg", transparent=True); plt.close(fig)

# --- Format
cf = count("format", multi=True)
S["format"] = {F[k]: v for k, v in cf.most_common()}
fmt_items = [(F[k], v) for k, v in cf.most_common()] + [("Online / webinar", 0)]
hbar("format", fmt_items, highlight=1, width=7.4, xmax=24)

# --- Harapan & kebimbangan
ch = count("harapan", multi=True)
S["harapan"] = {H[k]: v for k, v in ch.most_common()}
hbar("harapan", [(H[k], v) for k, v in ch.most_common()], highlight=3, width=7.6)
cw = Counter(r["bimbang"] for r in ROWS)
S["bimbang"] = dict(cw.most_common())
BIM = {"Umum": "Ada (tidak diperincikan)", "Ketepatan": "Ketepatan / kesahihan fakta", "Privasi data": "Privasi & kebocoran data", "Murid salah guna": "Murid salah guna AI"}
hbar("bimbang", [(BIM[k], v) for k, v in cw.most_common() if k != "Tiada"], highlight=2, width=5.4,
     xmax=9)

S["hubungi_ya"] = sum(r["hubungi"] == "Ya" for r in ROWS)

# --- Skor kebarangkalian kejayaan (model berwajaran, telus)
f_minat = (cs["Ya"] + 0.5 * cs["Mungkin"]) / N
f_bayar = sum(cp[k] for k in ["<RM40", "RM40-80", "RM81-100"]) / N
f_perlu = sum(cj[k] for k in ["5-10", "11-20", ">20"]) / N
f_format = cf["BKL"] / N
f_lead = S["hubungi_ya"] / N
W = [("Minat sertai kelas (Ya + ½ Mungkin)", f_minat, 0.30),
     ("Sanggup bayar (> RM0)", f_bayar, 0.25),
     ("Ada keperluan (≥5 jam/minggu kerja luar PdP)", f_perlu, 0.15),
     ("Pilih bengkel di sekolah", f_format, 0.15),
     ("Komitmen: minta dihubungi", f_lead, 0.15)]
S["skor_komponen"] = [(a, round(100 * b), int(100 * c)) for a, b, c in W]
S["skor"] = round(100 * sum(b * c for _, b, c in W))

# carta skor komponen
fig, ax = plt.subplots(figsize=(8.2, 3.3))
labs = [f"{a}  ·  wajaran {int(c*100)}%" for a, _, c in W][::-1]
vals = [round(100 * b) for _, b, _ in W][::-1]
bars = ax.barh(labs, vals, color=GOLD, height=0.6, edgecolor="white", linewidth=2)
ax.barh(labs, [100 - v for v in vals], left=vals, color="#ECE8DF", height=0.6, edgecolor="white", linewidth=2)
for b, v in zip(bars, vals):
    ax.text(v - 2, b.get_y() + b.get_height() / 2, f"{v}%", ha="right", va="center",
            fontsize=12.5, fontweight="bold", color=INK)
ax.set_xlim(0, 100); ax.xaxis.set_visible(False); ax.tick_params(axis="y", length=0, pad=8)
fig.tight_layout(); fig.savefig(OUT / "skor.svg", transparent=True); plt.close(fig)

(OUT.parent / "stats.json").write_text(json.dumps(S, ensure_ascii=False, indent=1))
print(json.dumps(S, ensure_ascii=False, indent=1))
