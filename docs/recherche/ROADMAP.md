# Feuille de route

*État initial (9 nov. 2026), posé à la création de la branche. La première nuit le réécrit entièrement.*

## Où on en est

| Brique | État | Où |
|---|---|---|
| Dynamique de descente dans le repère du site (gravité d'Encelade + $J_2$, marée de Saturne, Coriolis, centrifuge), conversions CR3BP ↔ site | fait | `simulation/descent.py` |
| Pas discrets LTI (LCvx) et LTV (SCvx, SDP), bruit de Van Loan | fait | `autonomy/steps.py` |
| LCvx Encelade rejoué dans la dynamique complète | exemple | `autonomy/lcvx_example.py` |
| SCvx impulsionnel de Tomohiro porté en Python, validé sur Ryugu contre Octave | fait | `autonomy/scvx/`, `autonomy/ryugu/` |
| Choix du modèle (2 corps / Hill / CR3BP), erreur de linéarisation de la gravité | note | `docs/maree-saturne-modele-dynamique.md` |
| Orbites de Boone recorrigées, freinage brut depuis le périapse | script | `simulation/boone.py`, `simulation/scripts/periapsis_braking.py` |

Sigles : LCvx (Lossless Convexification), SCvx (Successive Convexification), SDP (Semidefinite Programming, ici pour le covariance steering), LTI / LTV (Linear Time-Invariant / Time-Varying), CR3BP (Circular Restricted Three-Body Problem).

## Prochaines étapes (provisoire)

1. Retours de Tomohiro du 9 nov. (`CONSIGNES.md`) : poussée dans $[0, T_{\max}]$, vérifier $T_{\max}$, départ à l'apoapse, balayage des 4 orbites de Boone.
2. Brancher le SCvx sur la dynamique Encelade et le comparer au LCvx sur les mêmes scénarios.

## Publiable ou non

Rien d'évalué pour l'instant.

## Notations ajoutées par la recherche quotidienne

Les notations de `docs/maree-saturne-modele-dynamique.md` font foi. Nouveaux symboles :

| Symbole | Signification | Introduit le |
|---|---|---|
