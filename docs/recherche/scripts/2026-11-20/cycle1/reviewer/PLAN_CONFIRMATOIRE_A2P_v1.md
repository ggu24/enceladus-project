# Plan du confirmatoire de A″ — v1 (Reviewer, 20 nov. 2026, 03:40 Paris) — À HACHER AU CYCLE 2, après les points ☐

La v1 remplace la v0 (`PLAN_CONFIRMATOIRE_A2P_v0.md`) pour tout ce qui est écrit ici. **Le reste de la v0 s'applique** :
- §2 : configuration et sha de départ ;
- §4 : critère principal et co-critères ;
- §5 : statistiques ;
- §7 : arrêt dur, aucun tirage refait, aucune exclusion.

**Ce plan n'autorise aucun tirage dans 1100–1999 avant son hachage.**

## Configuration

**A″** : `$C orb=… $F dhat=3 dhf=rls gb=1 hsub=1 dmf=2 tov=1 dtab=<table> sb=<s_b>`
- garde-fou avec `gbt` = 1e-3 ;
- SCvx déclenché, `dhs` = 0,005 (valeur par défaut) ;
- exclus : C2, `hsub=2`, gel de $\hat\delta$ (sauf ☐4).

**Bras A** : les mêmes options, sans `dhat`, `dhf`, `gb` ni `hsub`.

**Patchs à faire avant le hachage**, chacun contrôlé sur la graine 2000 : identique à `A2P_P1` et `A2P_P4` sans l'option, et identique avec une table constante.
- `dtab` : il recalcule par tirage `THF` (l. 41), `VERT` (l. 85), `wtrue`/DCOMP et `tov_rec`. `VERT` est activé pour toutes les graines.
- `dmf=2`.

## Graines, $\delta$ et blocs

**Loi de $\delta$ : uniforme stratifiée sur [−2 ; +2] %**, selon la formule du Théoricien. Par bloc de n graines : $\delta_i=-2+4(i-\tfrac12+u_i)/n$ %, avec $u_i\sim\mathcal U(-\tfrac12,\tfrac12)$, puis permutation tirée par une graine de table. Le tout est écrit dans une table CSV hachée.

| Bloc | Orbite | Graines | Bras | Processus | Priorité |
|---|---|---|---|---|---|
| L2 | NRHO L2 | 1100–1489 (390), stratifié sur les 390 | A″ | 1 | 1 |
| A | NRHO L2 | 1100–1199 (100), mêmes $\delta$ | A | 2 | 2 |
| P3 | halo P3 | 1500–1889 (390), stratifié | A″ | 2 | 3 |

**Budget** : 880 tirages × 25 s ≈ 6,1 h-cœur, soit ≈ 3,1 h sur 2 cœurs. Le tirage moyen mesuré ce soir prend 16 s.

## Hypothèses et règles

**H1 (L2)** : au plus 1 échec sur 390, soit ≥ 99,0 % à 90 % (CP unilatérale ; 388 tirages suffisent).
- 0 échec : ≥ 99,41 %.
- 2 échecs : on rapporte la borne obtenue (98,6 %) et H1 est rejetée.

**H2** : McNemar exact unilatéral, A″ contre A, sur 1100–1199.

**Futilité** : arrêt de L2 si ≥ 3 échecs sur les 100 premières graines. Le seul regard intermédiaire autorisé est le **comptage** des échecs.

**Revendications rapportées séparément :**
- inconditionnelle : « ≥ 99 % pour δ ~ U[−2 ; 2] % » ;
- strate de déficit [0,5 ; 2] % (146 graines) : 0 échec rapporté, non testé à 99 %.

**Arrêt** : $H_{\text{stop}}$ = heure du rapport moins 25 min. Le n analysé est celui des tirages contigus terminés.

## À trancher au cycle 2, avant le hachage

- ☐1 **$s_b$** : 31 µg par défaut. 100 µg (vérité et filtre cohérents) si le test `sb=9.8e-4`, A″, $\delta$ = 2 %, 2000–2029 fait ≥ 29/30.
- ☐2 **Ablation $e_u$ de l'Expérimentateur.** Si le couplage passe par l'observation de $\hat\delta$ : corriger l'estimateur et **reporter au 22**.
- ☐3 Patchs `dtab` et `dmf=2` contrôlés ; sha de tous les fichiers ; script de statistiques haché.
- ☐4 Gel de $\hat\delta$ dès le nœud 32 (Théoricien) : seulement s'il est testé sur 30 graines avec un défaut identique. Sinon, exclu.
- ☐5 Plafonnement de la poussée vraie à $T_{\max}$ (`tov`) : patch, ou déclaration.
