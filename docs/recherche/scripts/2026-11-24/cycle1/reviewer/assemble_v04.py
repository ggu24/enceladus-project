"""Assemble PAPIER_IAC_v0_4.md = v0.3 + §1/§10 (Reviewer) + §3 (ex-§4 Théoricien) + §4 Navigation (Reviewer)
+ §6 (Théoricien, élagué) + tableau Q103 (Expérimentateur) + corrections I4, E3, T2, T6, T7, R3 + Iskender.
Chaque remplacement exige une occurrence unique (assert)."""
import re, sys, pathlib
SC = pathlib.Path('/tmp/claude-0/-home-claude-enceladus-project/6c983bb7-3d96-5343-9470-ce8d69ea99b3/scratchpad/cycle1')
REPO = pathlib.Path('/home/claude/enceladus-project/docs/recherche/scripts')
v3 = (REPO / '2026-11-23/cycle4/reviewer/PAPIER_IAC_v0_3.md').read_text()
s110 = (SC / 'reviewer/PAPIER_S1_S10_v0_4.md').read_text()
s4 = (SC / 'theoricien/S4_GUIDANCE_FORMULATION.md').read_text()
s6 = (SC / 'theoricien/S6_P25_v4.md').read_text()
q103 = (SC / 'experimentateur/q103/TABLE_Q103_paper.md').read_text()
EXT = SC / 'reviewer/extra_v04.md'
extra = EXT.read_text()

def block(text, start, end):
    i = text.index(start); j = text.index(end, i)
    return text[i:j]

def rep(text, old, new, count=1):
    n = text.count(old)
    assert n == count, (n, old[:80])
    return text.replace(old, new)

def xsec(name):
    return block(extra, f'@@{name}@@\n', f'@@END {name}@@').split('\n', 1)[1]

# ---------- §1 et §10 (Reviewer) ----------
S1 = block(s110, '## 1. Introduction', '---\n\n## 10. Conclusion').rstrip() + '\n'
S10 = block(s110, '## 10. Conclusion', '---\n\nFR — vérifications').rstrip() + '\n'
S1 = rep(S1, 'We find that, in a convex replanning loop at a thrust-to-weight ratio of 1.5, an unmodelled thrust deficit of well under one percent is enough to consume the withheld reserve and to make the late subproblems infeasible (Section 5).',
 'We find that, in a convex replanning loop at a thrust-to-weight ratio of 1.5, an unmodelled thrust deficit of well under one percent is enough, in our measurements, to make the late subproblems infeasible (Section 5); once the deficit is estimated and compensated, the estimate consumes the withheld reserve in closed form (Section 6). <!-- src : correction demandée par le Théoricien (theoricien/CRITIQUE.md (b)) : « consume » n\'est démontré que pour le déficit estimé (Prop. 1) -->')
S1 = rep(S1, 'with a rule that releases the reserve of a replan when its convex subproblem needs virtual control.',
 'with a rule that releases the reserve of a replan, with additional solver iterations, when its convex subproblem needs virtual control.')
S1 = rep(S1, 'Section 2 describes the mission and dynamics, Section 3 the guidance chain, Section 4 the navigation, and Section 5 the thrust deficit and its compensation. Section 6 states what can and cannot be said about re-solvability with a released reserve.',
 'Section 2 describes the mission and dynamics, Section 3 the guidance chain, Section 4 the navigation, and Section 5 the thrust deficit and its compensation. Section 6 states what can and cannot be said about re-solvability with a released reserve; Appendix A analyses the safety net.')

# ---------- §3 = formulation du Théoricien (renumérotée) ----------
S3 = block(s4, '## 4. Guidance formulation', '---\n\n## Notes du Théoricien')
S3 = S3.replace('## 4. Guidance formulation', '## 3. Guidance chain')
for a, b in [('### 4.', '### 3.'), ('Section 4.3', 'Section 3.3'), ('Sections 4.4–4.5', 'Sections 3.4–3.5'),
             ('Section 4.4', 'Section 3.4'), ('Section 4.6', 'Section 3.6'), ('Section [Navigation]', 'Section 4'),
             ('Table [4]', 'Table [3]')]:
    S3 = S3.replace(a, b)
S3 = rep(S3, 'If the planning bound $f_j$ jumps by more than 0.5 % of $T_{\\max}$ since the previous plan, the replan runs the full successive convexification of the previous paragraph instead.',
 'If the deficit estimate $\\hat\\delta$ has changed by more than 0.005 since the previous replan, the replan runs the full successive convexification of the previous paragraph instead. <!-- correction Ingénieur (ingenieur/CRITIQUE.md, T1 (i)) : déclencheur = saut de δ̂ (dpl, MF l. 90–91, 389–390), pas de f_j -->')
S3 = rep(S3, 'mass flow suit la poussée réelle (dmf=1) : MF.py l. 42', 'mass flow suit la poussée réelle (dmf=1) : MF.py l. 39 (correction Ingénieur)')
S3 = rep(S3, '[Açıkmeşe & Ploen 2007]', '[acikmese2007] <!-- [ABSTRACT SEULEMENT / NON LU au registre : à lire ou remplacer par malyuta2021tutorial] -->')
S3 = rep(S3, 'and commands $\\vec u/(1-\\hat\\delta_j)$, clipped in norm to $T_{\\max}/m$.',
 'and commands $\\vec u/(1-\\hat\\delta_j)$, clipped in norm to $T_{\\max}/m$; under saturation this clipping also reduces the vertical component, which matters for the safety net (Section 9). <!-- correction Ingénieur T1 (iii), Q104 -->')
S3 = rep(S3, '**Safety net.** If the replan at node 38 is infeasible or needs $\\lVert\\nu\\rVert_\\infty>10^{-3}$, the convex plan is abandoned and a hand-written vertical-priority law takes over until touchdown (description in Section 3 of v0.3; analysis in Section 9).',
 xsec('NET'))
S3 = rep(S3, '**Success criterion.** Section 5 (text ready in v0.3, l. 81).', 'The success criterion is defined in Section 5.')
S3 = S3.rstrip() + '\n\n(Fig. [F2]: `experimentateur/figs/fig_F2_chain.png`.)\n'

# ---------- §6 = P25 v4 du Théoricien, élagué ----------
S6 = block(s6, '## 6. Re-solvability with a thrust reserve', '---\n\n## Notes du Théoricien')
for a, b in [('Section 4.3', 'Section 3.3'), ('Section 4.5', 'Section 3.5')]:
    S6 = S6.replace(a, b)
S6 = rep(S6, '> **Proposition 1 (released margin under compensation).** Under (Hδ), with $\\hat\\delta$ constant between $j\'$ and $j$ and no release,',
 '> **Proposition 1 (released margin under compensation).** Under (Hδ), in real-time-iteration mode (no full re-convexification between $j\'$ and $j$, Section 3.3), with $\\hat\\delta$ constant between $j\'$ and $j$ and no release,')
S6 = rep(S6, '*Table [6]: margin $\\eta_j/\\min\\bar a_k$ released at each change of $\\beta^\\star$, in % of $T_{\\max}$, under (10) with constant $\\hat\\delta$.*',
 '*Table [6]: margin $\\eta_j/\\min\\bar a_k$ released at each change of $\\beta^\\star$, in % of $T_{\\max}$, under (10) with constant $\\hat\\delta$. The last column is $\\beta_{24}-\\max(\\hat\\delta,0)$, the part of the reserve not already used by a positive deficit estimate.* <!-- précision de légende : experimentateur/CRITIQUE.md (d) -->')
p2 = block(S6, '> **Proposition 2 (window-limited release).**', '> **Corollary 1')
S6 = S6.replace(p2, '')
S6 = rep(S6, 'The rule that was tested is the global one; Proposition 2 describes a variant that was **not** tested.',
 'The rule that was tested is the global one. A variant that releases the reserve only on the commands executed before $j_r^+$ would satisfy (C) by construction and keep the margin of Lemma 1 at $j_r^+$; it was **not** tested. <!-- ex-Prop. 2 du Théoricien, retirée du corps (non testée) : S6_P25_v4.md l. 78–81 -->')
S6 = rep(S6, '| Proposition 2: window-limited release keeps the margin | proved; variant **not tested** |\n', '| Window-limited release (variant) | **not tested** |\n')
S6 = rep(S6, 'An infeasible replan is therefore never missed, except when $0<\\lVert\\nu\\rVert_\\infty\\le\\bar\\nu$. <!--',
 'An infeasible replan is therefore never missed, except when $0<\\lVert\\nu\\rVert_\\infty\\le\\bar\\nu$; in the second campaign, 100 of the 3900 NRHO-L2 replans (2.6 %) ended with $10^{-6}\\le\\lVert\\nu\\rVert_\\infty\\le10^{-3}$ and were executed without release (exploratory count). <!-- zone muette : theoricien/zone_nu_sortie.txt, recompte experimentateur/critique/recompte_zone_nu_sortie.txt (100/3900 strictement sans libération) --> <!--')
S6 = rep(S6, 'sizing the reserve from navigation statistics relates to stochastic throttle margins [Ridderhof & Tsiotras 2021].',
 'sizing the reserve from navigation statistics relates to stochastic throttle margins [ridderhof2019scitech; ridderhof2021thesis]. Worst-case thrust and mass uncertainty has been folded into the input tightening of a tube MPC for rendezvous [iskender2026], without online estimation. <!-- iskender2026 : arXiv:2608.08921, éq. 12 et 17e, lu en entier par la Veille (V1), vérifié par le Théoricien (theoricien/CRITIQUE.md (c)) -->')
S6 = rep(S6, '| Proposition 1: reserve consumed by the estimated deficit | proved (one line); closed form checked numerically |',
 '| Proposition 1: reserve consumed by the estimated deficit | proved (one line); closed form checked numerically (two independent scripts) |')
S6 = S6.replace('Lemma 1 (i)–(iii): feasibility test, defects, probabilistic version, convex allocation | proved [LV2]',
 'Lemma 1 (i)–(iii): feasibility test, defects, probabilistic version, convex allocation | proved [LV2] <!-- [À CONSOLIDER] preuve de LV2 non relue ligne à ligne ce cycle -->')

# ---------- assemblage ----------
out = v3
out = rep(out, block(out, '# Papier IAC 2027 — brouillon assemblé v0.3', '## Abstract (v2.2)'), xsec('HEAD') + '\n---\n\n')
out = rep(out, block(out, '## 1. Introduction', '---\n\n## 2. Mission'), S1 + '\n')
# §2
out = rep(out, '## 2. Mission and dynamics (partial)', '## 2. Mission and dynamics (partial: Boone orbits, ΔV and F1 still missing)')
out = rep(out, 'a single throttleable engine of 500 N maximum and 150 N minimum thrust, and a specific impulse of 370 s;',
 'a single throttleable engine of 500 N maximum thrust and a specific impulse of 370 s (a 150 N minimum thrust is assumed for the engine but not imposed by the planner in the campaigns);')
out = rep(out, '<!-- src: 2026-11-22/cycle1/experimentateur/TW_ENCORE.md l. 15–22 (simulation/descent.py l. 32–38) [REPRIS] ;',
 '<!-- src: 2026-11-22/cycle1/experimentateur/TW_ENCORE.md l. 15–22 (simulation/descent.py l. 32–38) [REPRIS] ; T_min non imposé : mc_term_TR.py l. 75, 99–101, apo.py l. 25 (T2, vérifié par I et E) ;')
out = rep(out, '$g_E = GM/R^2 = 0.1135$ m/s²', '$g_E = Gm_E/R^2 = 0.1135$ m/s²')
out = rep(out, block(out, 'At full thrust, the propellant would be exhausted in 1988 s,', 'Low authority, rather than propellant,'), xsec('NOMINAL') + ' ')
out = rep(out, '⟨MANQUE : orbites de Boone (NRHO-L2, halo P3), désorbitation (5.44 kg), ΔV, F1 ; paragraphe d\'antériorités (texte proposé : `2026-11-23/cycle2/theoricien/LEMME_FILET.md` §3, à vérifier contre Açıkmeşe 2011).⟩',
 xsec('L4') + '\n\n⟨MANQUE : orbites de Boone (NRHO-L2, halo P3), ΔV de désorbitation (6.58 m/s, 5.44 kg), F1.⟩')
# §3 et §4
out = rep(out, block(out, '## 3. Guidance chain (only the safety-net sentence so far)', '---\n\n## 4. Navigation'), S3 + '\n')
out = rep(out, block(out, '## 4. Navigation', '---\n\n## 5. Thrust deficit'), xsec('NAV') + '\n')
# §5 : placeholder conservé, + renvoi
out = rep(out, '⟨VIDE — seuil 0,55–0,7 %, A″ (borne $\\min(1-\\beta_j,1-\\hat\\delta)T_{\\max}$ + estimateur), ablation, A‴ = A″ + `nurel`.⟩',
 '⟨VIDE — seuil 0,55–0,7 %, ablation, justification de ±2 % (Apollo 14 +0,7–0,9 %, avvenire1972a14dps) et δ constant (non testé : δ dépendant de la manette) ; la formulation A″/A‴ est maintenant au §3.5 : ce §5 ne garde que le mécanisme, les chiffres et le critère.⟩')
# §6
out = rep(out, block(out, '## 6. Re-solvability with reserve (P25)', '---\n\n## 7. Pre-registered'), S6 + '\n')
# §7 (R3)
out = rep(out, 'All confirmatory campaigns in this paper therefore followed a written plan that was hashed (SHA-256) before the first run, and a results template, also hashed before the end of the run, that fixed every sentence of this section up to the numbers in brackets.',
 xsec('S71'))
out = rep(out, '- the random seeds, in ranges that no earlier result file contains (checked by scanning every result file of the repository on launch day);',
 '- the random seeds, in ranges that no earlier result file contains (checked by scanning every result file of the repository on launch day), except seeds 440–499 of C0, reused by design to pair a safety-net cost measurement;')
out = rep(out, '| C0 (17–18 Nov.) | A, nominal thrust | NRHO-L2 | 190–419, 440–499, 730–789 | 350 | reliability ≥ 99 % | 350/350, $\\underline p_{90}$ = 99.34 % |',
 '| C0 (17–18 Nov.)\\* | A, nominal thrust | NRHO-L2 | 190–419, 440–499, 730–789 | 350 | reliability ≥ 99 % | 350/350, $\\underline p_{90}$ = 99.34 % |')
out = rep(out, '| C0 | A, nominal thrust | Halo-P3 | 190–419 | 230 | reliability ≥ 99 % | 230/230, 99.00 % |',
 '| C0\\* | A, nominal thrust | Halo-P3 | 190–419 (same seeds as L2) | 230 | reliability ≥ 99 % | 230/230, 99.00 % |')
out = rep(out, 'Caveat : C0 au même standard (gabarit haché, graines réservées) ? [SUPPOSÉ, à vérifier : MANQUES rang 6]. C3 : la note de bas de tableau doit dire « parameters chosen on seen seeds ; chain A″ only ». -->',
 'C0 : statut tranché le 24, reviewer/STATUT_PREREG_C0.md (vérifié aussi par I et E) -->\n\n\\*C0: written, time-stamped plans without a results template; see Section 7.1. The L2 and P3 series share seeds and are not pooled. C3: net parameters chosen on seen seeds; chain A″ only.')
# §8 : tableau Q103 en tête, corrections E3
qt = block(q103, '| Campaign | Chain |', '*Notes.*')
qn = block(q103, '*Notes.*', '\x00') if '\x00' in q103 else q103[q103.index('*Notes.*'):]
qt = qt.replace('| 25 | 13/25 | 37.51 % | 12/25 | 33.77 % |', '| 25 | 13/25 | — | 12/25 | — |').replace('| 25 | 25/25 | 91.20 % | 23/25 | 80.09 % |', '| 25 | 25/25 | — | 23/25 | — |')
qt = qt.replace('| C0 | A | NRHO-L2 |', '| C0\\* | A | NRHO-L2 |').replace('| C0 | A | Halo-P3 |', '| C0\\* | A | Halo-P3 |')
Q = ('### 8.0 All campaigns under both criteria (Table [8a])\n\n<!-- src : experimentateur/q103/TABLE_Q103_paper.md (q103_deux_criteres.py → q103_sortie.txt, recalculé depuis les jsonl le 24 nov., relancé à l\'identique par l\'Ingénieur) ; bornes des lignes « net seeds only » retirées par le Reviewer (sous-population choisie, pas une fiabilité) -->\n\n'
     + qt + qn.strip() + ' \\*C0: see Section 7.1. No campaign reaches 99 % at the true site (highest lower bound 93.1 %).\n\n')
out = rep(out, '## 8. Results\n\n', '## 8. Results\n\n' + Q)
out = rep(out, 'On the 15 seen failure or safety-net cases, the rule recovered 15. <!-- src: CHIFFRES_CLES.md l. 40 [REPRIS] -->',
 'On the 17 seen failure or safety-net cases, the rule recovered all 17. <!-- src: experimentateur/verif8/verif_s8_sortie.txt l. 12 (« graines vues nurel : 17/17 principal, filets 0 ») ; v0.3 écrivait 15 (CHIFFRES_CLES.md l. 40) : correction E3 -->')
out = rep(out, 'the same seeds all succeeded under A‴.', 'the same seeds all succeeded under A‴, one of them (seed 3277) after a safety-net activation. <!-- E3 : verif_s8_sortie.txt l. 21 (A3 sur 3100–3299 : 1 filet [3277]) -->')
out = rep(out, 'The accelerometer bias was drawn from $\\mathcal N(0,(100\\ \\mu g)^2)$,', 'The accelerometer bias was drawn from $\\mathcal N(0,(100\\ \\mu g)^2)$ ($g$ = 9.80665 m/s²),')
out = rep(out, '(Fig. [F6].)', '(Fig. [F6]: `experimentateur/figs/fig_F6_H2_bw.png`.)')
out = rep(out, '(Fig. [F7].)', '(Fig. [F7]: `experimentateur/figs/fig_F7_mechanism.png`; post hoc, seen seeds.)')
# §9
out = rep(out, block(out, '⟨MANQUE : paragraphe générique', '**Safety-net stopping condition (post hoc).**'), xsec('LIM9') + '\n\n')
lem = block(out, '> **Assumptions.** (A1)', 'At 500 N the cap $a_{zc}$')
LEM = lem
out = rep(out, lem, xsec('STOP9') + '\n\n')
out = rep(out, 'Applied after the fact to the 43 net activations', xsec('Q104') + ' Applied after the fact to the 43 net activations')
out = rep(out, 'condition (S) classifies 42 of the 43 earlier activations and 24 of the 25 pilot activations (with $a_{zc}$ instead of $a_{\\text{net}}$: 25 of 25).',
 'condition (S) classifies 42 of the 43 earlier activations and 24 of the 25 pilot activations; the exception (seed 5053) did not stop but drifted onto the site and touched down at about 1 m/s. <!-- T6 / TABLE_NOTATIONS_v0_4.md §4 ; 25/25 avec a_zc : NOTE_THEORICIEN_C3.md l. 49–50, juste pour une mauvaise raison -->')
out = rep(out, '$$h_s = h_0-\\frac{w_0^2}{2a_{\\text{net}}} < H_G = 2\\ \\text{m},$$', '$$h_s = h_0-\\frac{w_0^2}{2a_{\\text{net}}} < h_{\\text{lock}} = 2\\ \\text{m},$$')
fr = block(out, '*(FR : le « 24/25 avec $a_{\\text{net}}$ »', '> **Proposition 3')
out = rep(out, fr, '')
p3 = block(out, '> **Proposition 3 (required-deceleration cap;', 'The price is horizontal:')
P3 = p3
out = rep(out, p3, '')
out = rep(out, 'The price is horizontal:', 'A modified net law whose upward limit is $\\max(a_{zc},k_{\\text{fb}}a_{\\text{req}})$, with $a_{\\text{req}}$ the deceleration needed to stop above a height $h_{\\text{fb}}$, attains the bound (12) for every law when the thrust saturates (Appendix A, Proposition A.2). The price is horizontal:')
out = rep(out, 'under estimation errors the hover sinks', 'under estimation errors the hover sinks (exploratory)')
# §10
out = rep(out, block(out, '## 10. Conclusion', '\x00') if '\x00' in out else out[out.index('## 10. Conclusion'):], S10 + '\n---\n\n' + xsec('APPA') + '\n\n' + LEM.replace('**Lemma 1 (stopping bound', '**Lemma A.1 (stopping bound').replace('bound of Lemma 1', 'bound of Lemma A.1') + P3.replace('**Proposition 3 (required-deceleration cap', '**Proposition A.2 (required-deceleration cap').replace('follows from Lemma 1', 'follows from Lemma A.1').replace('\\varepsilon', '\\epsilon_a') + '\n---\n\n' + xsec('REFS'))
# lemma refs
out = out.replace('outside Lemma 1.', 'outside the stopping bound (12).')
(SC / 'reviewer/PAPIER_IAC_v0_4.md').write_text(out)
print('ok', len(out.split()), 'mots')
for pat in ['⟨VIDE', '⟨MANQUE', 'Lemma 1', 'Proposition 2', 'Lemma 2', 'GM/R^2', '150 N minimum', '217.3', 'first']:
    print(pat, len(re.findall(re.escape(pat), out)))
