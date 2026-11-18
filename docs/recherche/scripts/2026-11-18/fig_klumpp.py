"""Figure 2 du papier (nuit du 18 nov. 2026) : loi classique de type Apollo (Klumpp) vs chaîne convexe.
(a) ergols appariés sur les 60 graines neuves 730–789 (MC pré-enregistré) ; (b) attribution de l'écart au nominal
(références convexes en boucle ouverte du Théoricien, TF_b3.jsonl ; nominal K figé, N_d088c.jsonl).
Usage : python docs/recherche/scripts/2026-11-18/fig_klumpp.py"""
import json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

H = os.path.dirname(os.path.abspath(__file__))
E = os.path.join(H, "cycle1", "experimentateur")
OUT = os.path.join(H, "..", "..", "..", "figures", "recherche", "2026-11-18_klumpp_vs_convexe.png")

def load(p):
    return {d["i"]: d for d in map(json.loads, open(p)) }

A = load(os.path.join(E, "final", "FINAL_L2_730_789.jsonl"))
K = load(os.path.join(E, "K", "K_L2_730_789.jsonl"))
ids = sorted(set(A) & set(K))
fa = np.array([A[i]["fuel"] for i in ids]); fk = np.array([K[i]["fuel"] for i in ids])
d = fk - fa

fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].scatter(fa, fk, s=14, color="#3a6ea5")
lo, hi = 214, 256
ax[0].plot([lo, hi], [lo, hi], color="0.6", lw=0.8, ls="--", label="K = A")
ax[0].axhline(274, color="#b03a2e", lw=0.8)
ax[0].set_xlim(lo, hi); ax[0].set_ylim(lo, 276)
ax[0].text(lo + 1, 271, "budget 274 kg", color="#b03a2e", fontsize=8)
ax[0].set_xlabel("ergols, chaîne convexe A (kg)"); ax[0].set_ylabel("ergols, loi de Klumpp K (kg)")
ax[0].set_title(f"(a) {len(ids)} paires, 60/60 et 60/60 posés\n$d$ = K − A = {d.mean():+.1f} kg (médiane {np.median(d):+.1f})", fontsize=9)
ax[0].legend(fontsize=8, loc="lower right")

# (b) attribution au nominal (valeurs du rapport du Théoricien, critique croisée 03:20 ; désorbitation comprise)
lab = ["convexe\n$t_f$ libre", "convexe\nmême $t_f$", "convexe même\n$t_f$ + allumage", "Klumpp figée\n(η ≥ 0,88)", "Klumpp\n(η ≥ 0,90)*"]
val = [217.85, 234.64, 240.97, 242.53, 233.58]
col = ["#3a6ea5", "#7f9fc4", "#a9bfd8", "#c0392b", "#e6a39b"]
ax[1].bar(range(5), val, color=col)
for k, v in enumerate(val):
    ax[1].text(k, v + 0.4, f"{v:.1f}", ha="center", fontsize=8)
ax[1].set_xticks(range(5)); ax[1].set_xticklabels(lab, fontsize=7)
ax[1].set_ylim(205, 250); ax[1].set_ylabel("ergols au nominal sans bruit (kg)")
ax[1].set_title("(b) attribution au nominal : calage ≈ 23 kg, forme de loi ≈ 1,6 kg\n* 0,90 : 23/30 seulement en exploration (falaise)", fontsize=9)
fig.tight_layout()
fig.savefig(OUT, dpi=110)
print(OUT, f"d moyen {d.mean():.3f} kg")
