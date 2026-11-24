"""Critique croisee c1 : Lemma 2 (ex-Lemma 1 du filet) applique a l'etat d'entree du filet (ANA_Q104_sortie.txt de l'Ingenieur).
Prediction w_td = sqrt(w0^2 - 2 a h0) avec a = a_zc (0,040, wvp) ou a_net = a_zc - delta(g + a_zc) (A''), g = 0,1135 approx (g local au pole ~ g_E).
Pas une prevision aveugle : calculee apres lecture des resultats ; seul l'etat d'entree sert."""
import math
g=0.1135; azc=0.04
rows={5006:(375.2,5.677,0.0098,1.795,1.495),5089:(376.1,5.887,0.0188,2.532,2.135),5072:(364.2,6.534,0.0063,3.755,3.677),
      5110:(358.1,5.736,0.0079,2.222,2.043),5053:(399.8,5.557,0.0177,1.003,0.996),5056:(382.4,5.227,0.0083,1.012,1.012)}
for s,(h0,w0,d,obsA,obsW) in rows.items():
    anet=azc-d*(g+azc)
    f=lambda a: math.sqrt(max(w0**2-2*a*h0,0))
    print(f"{s}: delta_hat={d:.4f} a_net={anet:.4f} | pred A'' (a_net) {f(anet):.3f} obs {obsA} | pred wvp (a_zc) {f(azc):.3f} obs {obsW} | seuil 1.5 : {'sauve' if f(azc)<=1.5 else 'non'}")
