# Veille ciblée, cycle 2 (nuit du 18 nov. 2026)

Sujet : choix optimal de l'instant d'allumage ou du temps final en descente propulsée.

## 1. Priorité : Lu 2018 (UPG), inaccessible légalement

- **Référence.** P. Lu, « Propellant-Optimal Powered Descent Guidance », JGCD 41(4):813–826, 2018, doi:10.2514/1.G003243. Absent de LITTERATURE.md (grep `lu2018`, `Propellant-Optimal`, `Universal Powered` : 0 résultat).
- **Ce que j'ai essayé.**
  - API NTRS (`ntrs.nasa.gov/api/citations/search`) : aucune notice pour Lu 2018.
  - arXiv (API, `ti:"powered descent guidance" AND au:Lu`) : rien.
  - Recherche web : aucune page d'auteur ni dépôt ouvert.
- **Deux suites de Lu, elles aussi absentes de LITTERATURE.md :**
  - Lu & Callan, « …Revisited », JGCD 46(2), 2023, doi:10.2514/1.G007214 (NTRS 36502078811081) ;
  - Lu & Davami, « Rethinking Propellant-Optimal Powered Descent Guidance », JGCD 47(10):2016–2028, 2024, doi:10.2514/1.G008343 (NTRS 49143984993270).
- **Blocage.** NTRS a les deux suites en « Accepted Manuscript » (dépôt CHORUS du 2026-11-16), mais avec `downloadsAvailable: false` : on a la notice, pas le PDF. Une prochaine nuit peut réessayer, l'embargo ayant pu être levé entre-temps.

## 2. Papier lu : Frenkel & Shaferman 2026

- **Référence.** R. Frenkel, V. Shaferman (Technion), « Optimal Powered Descent Guidance with Pyramid-Shaped Approach-Angle Constraints ».
  - Préprint arXiv:2606.17280v1 (eess.SY), 15 juin 2026, soumis à une revue, 36 p.
  - Version courte : AIAA SciTech 2026, papier 2026-2167, doi:10.2514/6.2026-2167. Le préprint n'a pas encore de DOI de revue.
- **Éditeur.** arXiv (préprint) ; AIAA pour la version conférence.
- **PDF.** https://arxiv.org/pdf/2606.17280
- **Absent de LITTERATURE.md.** grep `2606.17280`, `Frenkel`, `Shaferman`, `pyramid` : 0 résultat.
- **Fichier.** `2026_Frenkel_pyramid-approach-angle-PDG.pdf`, dans …/cycle2/veille/dl/.
- **Lu en entier :** oui (curl arXiv puis pdftotext, 36 pages, annexes A à E comprises).
- **Catégorie.** `01 LCvx - atterrissage propulse` (descente propulsée, même si la méthode est indirecte). Si l'on veut regrouper les papiers « temps final libre », `02 SCvx, PTR - convexification sequentielle` est un second choix.

**Problème.** La loi minimise l'effort $J=\tfrac12\int\|u\|^2dt$ (éq. 7), à temps final libre. Elle impose $x(t_f)=0$ et garde la trajectoire dans une pyramide inversée de sommet le site (éq. 13–14). Le cadre est un point matériel à gravité constante, sans borne de poussée, sans masse variable et sans coût en ergols.

**Pourquoi.** Les lois optimales en ergols sont bang-bang, en boucle ouverte, « saturated near the terminal phase » (§I). Les auteurs veulent une loi analytique, continue et contrainte.

**Méthode.**
- Principe du minimum de Pontryagin avec contraintes d'état d'ordre 2. Les arcs s'enchaînent : libre, puis sur un plan (une face), puis sur une ligne (une arête). Les conditions de saut suivent Speyer–Bryson (éq. 52).
- Loi fermée (éq. 75) : sur l'arc libre, $u=-6r/t_{go}^2-4V/t_{go}-g$ (éq. 76, 104), soit la loi de D'Souza 1997. Sur un arc contraint, la composante normale annule la gravité (éq. 32, 45).
- Temps final optimal par transversalité, $\mathcal H\equiv 0$ (éq. 78–79). Sans contrainte, c'est la plus petite racine réelle positive de la quartique $\|g\|^2t_f^4-4\|V_0\|^2t_f^2-24\,r_0^\top V_0\,t_f-36\|r_0\|^2=0$ (éq. 105). Sur une arête, seules les composantes le long de l'arête entrent (éq. 82).
- Théorème : chaque contrainte active raccourcit $t_f^*$ (éq. 83, preuve en annexe E).
- Fenêtres de $t_f$ admissibles pour éviter le sol (éq. 87–91). Si le $t_f^*$ calculé sort de sa fenêtre, il est remplacé par la borne la plus proche (§IV.G.2).

**Chiffres.**
- Cas lunaire (§V.A) : $r_0=[152{,}4;\ 30{,}5;\ -15{,}2]$ km, $V_0=[-914{,}4;\ 0;\ 200]$ m/s, $g=1{,}625$ m/s². On obtient $t_f=394{,}5$ s par l'éq. 82, avec une commande à 10 Hz.
- Erreurs au contact de l'ordre de $10^{-7}$ m et $10^{-6}$ m/s (Table 4).
- Coût : $J=2{,}32\cdot10^3$ m²/s³ avec contrainte, contre $2{,}18\cdot10^3$ sans contrainte, soit +6 % (Table 4). La trajectoire non contrainte traverse le sol (Fig. 4).
- Pyramide complète (§V.B, Fig. 7–9) : 9 vitesses initiales (±300 m/s) par position, toutes sans violation. Erreurs inférieures à $8\cdot10^{-6}$ m et à $2\cdot10^{-4}$ m/s. Attention : $t_f$ y est **fixe** pour tous les cas.

**Ce qui bloque, selon les auteurs.**
- Commande non bornée (§V.A) ; gravité constante et terrain plat (§II).
- Sur un arc contraint, la loi n'a pas de rétroaction normale. Une petite violation de tangence « can propagate » jusqu'au contact (§IV.E, Rem. 1).
- La loi passe en boucle ouverte pendant la seconde qui précède chaque transition (§V.A).
- Le cas où l'on choisit quelle face s'active est réglé hors ligne par $t_1$, $t_2$ (§V.B).
- Aucun bilan d'ergols, aucun MC, aucune erreur de navigation (constat, §V).

**Ce que ça change pour notre décomposition « marge d'allumage / forme de loi ».**
- **Pas de réponse sur l'allumage.** Le $t_f^*$ du papier est l'horizon optimal en *effort* d'une loi quadratique déjà en vol, pas l'instant d'allumage optimal en ergols. Il ne fournit aucun chiffre sur les 14,5 kg.
- **Un 3e point de comparaison possible.** La loi E-guidance / D'Souza (éq. 104–105) est celle que la Réf. [4] du papier dit optimale en effort sous gravité constante. Elle donne un $t_{go}$ analytique par une quartique, sans réglage à la main comme pour notre Klumpp. La faire tourner dans le même MC séparerait mieux les ~8,7 kg résiduels : combien vient de la forme quadratique de la loi elle-même, et combien de la façon de choisir $t_{go}$.
- **Une cause possible de la falaise.** La fenêtre de $t_f$ admissible (éq. 89 : $t_f\le-3r_{r0}/V_{r0}$) est une condition analytique de non-collision de la même famille que notre falaise à 0,5 s. Hypothèse à vérifier dans notre code, non testée : si l'allumage est retardé, $t_{go}$ peut sortir de sa fenêtre, et la loi ne pose plus.
- **Ce qui manque toujours.** Le papier rappelle (§I, Réf. [14–17]) que la question du chiffre sur l'allumage optimal en ergols reste chez Lu (UPG 2018, Lu & Callan 2023, Lu & Davami 2024, et Lu, « Implementable ε-Propellant-Optimal PDG », SciTech 2026, doi:10.2514/6.2026-0967). Aucun de ces quatre n'est en accès ouvert à ce jour.

## Candidat écarté (non lu)

- Saranathan, arXiv:2412.07960 (Adv. Space Res., doi:10.1016/j.asr.2025.04.029) : logique d'enchaînement des phases d'une EDL martienne, en méthode indirecte. L'altitude de PDI n'y est qu'une condition de bascule. Hors sujet, faute de temps.
