"""[Ingenieur, nuit du 17 nov. 2026, cycle 1] SCRIPT MC UNIQUE (mc_final.py) = fusion de
  - 2026-11-16/cycle4/reviewer/mc_ekf.py   (filet fb38=1..5, fbth ; defaut fb38=0)
  - 2026-11-16/cycle4/theoricien/mc_ekf.py (EKF 12 etats a biais de carte ebias=1, qm, ebs, ebsz ; defaut ebias=0)
  appliquee comme le diff (cycle3/reviewer/mc_ekf.py -> cycle4/theoricien/mc_ekf.py) sur la version Reviewer cycle 4.
  Importe mc_term_TR.py et seq.py LOCAUX (meme dossier ; ciblage dans autonomy/targeting.py). Nominal : homotopie par defaut (homot=1), TargetingError si l'erreur
  au periapse > tgtol (1 m) ; cache pickle nominal_<orb>[_seqtarget].pkl dans ce dossier (nomcache= pour un autre chemin).
  ATTENTION reproductibilite : les MC L2 du 16 nov. utilisaient seq.target (homot=0) ; rejouer avec homot=0 (cf. REPRO.txt).
Historique : Reviewer, nuit du 15 nov. 2026, cycle 1 : cas principal (NRHO L2, ENCORE, scen. B, porte 50 m, regle TR kappa) avec
NAVIGATION PAR FILTRE en boucle a la place du Gauss-Markov prescrit de mc_term_TR.py (importe tel quel pour sub/scvx/step_dense/terminal).
nav=gm  : modele prescrit d'origine (pour rejouer les graines du 14 avec traces).
nav=ekf : EKF a etat d'erreur (9 etats, repere du site, SI) : dr, dv, biais accelerometre b.
  - Allumage : erreur d'estime tiree de la covariance du filtre RF (tau_bias.py, tau=0, a=1e-8 km/s^2, biais 10 m, RF continu :
    0,491 km / 0,229 m/s par axe) [diagonale : correlations du filtre RF NON reprises, SUPPOSE].
  - Mecanisation inertielle : l'estime est propage NON LINEAIREMENT dans le modele complet (CR3BP + Encelade) avec l'acceleration
    de poussee MESUREE = commandee + (b - b_hat) + bruit blanc ; b ~ N(0, sb^2) tenu constant (biais residuel apres calibration en croisiere).
  - Covariance : F = [[0,I,0],[G(r),0,-I],[0,0,0]], G = gradient de gravite d'Encelade (point masse) ; Q = densite qa (VRW) et qb (marche du biais).
  - Mesures a chaque noeud (45 s) : altimetre (h < halt km), sigma = 1 m + palt*h, H = radiale ; TRN position 3D sigma strn des h < htrn.
    Residus calcules non lineairement (h(x_vrai)+bruit - h(x_hat)) -> EKF. Mise a jour de Joseph.
  - Phase verticale : biais tenu = erreur du filtre a la porte (comme l'original tient un biais tire de sig(N-1)).
  - NEES par noeud (9 etats et 6 etats) enregistre.
Usage : python mc_ekf.py scen=B kappa=1.5 nav=ekf n=150 i0=0 out=E_main.jsonl [trace=1]"""
import sys, os, json, time, numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mc_term_TR as M
model, ld, L, Sx, A = M.model, M.ld, M.L, M.Sx, M.A
kw = M.kw
NAV = kw.get('nav', 'ekf'); TRACE = int(kw.get('trace', 0))
SER0 = float(kw.get('ser0n', 491.1)); SEV0 = float(kw.get('sev0n', 0.2291))      # m, m/s par axe (tau_bias.jsonl, tau=0, a=1e-8, biais 10 m, cut 0)
SB = float(kw.get('sb', 3e-4)); QA = float(kw.get('qa', 2.5e-7)); QB = float(kw.get('qb', 1e-12))   # m/s^2 ; m^2/s^3 ; m^2/s^5 [SUPPOSE]
HALT = float(kw.get('halt', 20.0)); PALT = float(kw.get('palt', 0.01)); HTRN = float(kw.get('htrn', 5.0)); STRN = float(kw.get('strn', 20.0)); PTRN = float(kw.get('ptrn', 0.0))   # sigma TRN = max(strn, ptrn*h) par axe
# [Experimentateur, 19 nov. 2026 cycle 1, Q68] VOIE VERTICALE : perturbations de la VERITE seulement (EKF, R, Q et guidage inchanges). Defauts = code d'origine.
ASC = float(kw.get('asc', 0.0)); ABIAS = float(kw.get('abias', 0.0))   # altimetre vrai : h_mes = (1+ASC) h + ABIAS (m) + bruit ; EKF : h_mes = h + bruit
ALOSS = float(kw['aloss']) if 'aloss' in kw else None   # m : altimetre perdu (aucune mesure) quand h_vrai < ALOSS ; le bruit est tire quand meme (flux rn apparies)
AOUT = int(kw.get('aout', -1)); AOUTK = float(kw.get('aoutk', 10.0))   # aberrant : mesure altimetre du noeud AOUT decalee de +AOUTK sigma (pas de rejet dans l'EKF)
DTHR = float(kw.get('dthr', 0.0))   # deficit de poussee delta : acceleration de poussee reelle = (1-delta) x commandee ; debit massique = commande (Isp effectif x (1-delta))
DIMU = int(kw.get('dimu', 1))       # 1 : l'accelerometre mesure la poussee REELLE (l'EKF la voit) ; 0 : l'EKF propage la poussee commandee
DMF = int(kw.get('dmf', 0))   # [critique 19 nov.] 1 : debit massique suit la poussee REELLE (Isp inchange)
DCOMP = int(kw.get('dcomp', 0))   # [critique 19 nov.] 1 : estimateur ideal de delta : moteur commande u/(1-delta), plafonne a T_max (poussee reelle = u tant que possible)
THF = np.r_[(1.0 - DTHR) * np.ones(3), (1.0 - DTHR) if DMF else 1.0]; CURJ = [0]
# [Experimentateur 20 nov. c1] eu_ug : biais d'accelerometre VRAI le long de la poussee reelle (micro-g, signe + = l'accelerometre surestime la poussee),
#   NON modelise dans l'EKF (P0, Q inchanges) ; entre dans la mesure de poussee (mecanisation) et dans l'observation de delta_hat. Pas dans la verite.
# tov=1 : compte les noeuds/pas ou la poussee VRAIE depasse T_max (le modele ne plafonne pas la poussee vraie). Defauts : code d'origine.
EU = float(kw.get('eu_ug', 0.0)) * 9.80665e-6; EUM = kw.get('eum', 'both'); SBF = float(kw['sbf_ug']) * 9.80665e-6 if 'sbf_ug' in kw else None   # [c1 critique] eum : both | mech (mecanisation seule) | obs (observation de delta_hat seule) ; sbf_ug : prior de biais du FILTRE seul (le biais vrai reste tire avec sb)
TOV = int(kw.get('tov', 0)); TOVR = dict(nb=0, nt=0, rb=0.0, rt=0.0, nb_unc=0, rb_unc=0.0)


def eu_vec(w):
    nn = np.linalg.norm(w[:3])
    return EU / L * np.asarray(w[:3], float) / nn if (EU and nn > 0) else np.zeros(3)


def tov_rec(w, x, k):
    if not TOV: return
    um = ld.T_max / L * np.exp(-x[6]); r = float(np.linalg.norm(wtrue(w, x)[:3]) / um)
    TOVR['r' + k] = max(TOVR['r' + k], r); TOVR['n' + k] += int(r > 1.0 + 1e-9)
    if k == 'b' and DHAT:
        ru = float(np.linalg.norm(np.asarray(w[:3], float)) / (1.0 - DH[0]) * (1.0 - DTHR) / um); TOVR['rb_unc'] = max(TOVR['rb_unc'], ru); TOVR['nb_unc'] += int(ru > 1.0 + 1e-9)
DUMPC = int(kw.get('dumpcert', 0)); CERTD = []   # [Ingenieur 20 nov. c1] dumpcert=1 : entrees du 1er appel RTI de chaque replanification -> cert_<out>_<graine>.npz (THEORIE_C1.md (b))
DTAB = None   # [Ingenieur 20 nov. c1] dtab=<csv> : delta PAR GRAINE (colonnes graine,delta) ; THF modifie EN PLACE avant chaque tirage (THF/VERT figes a l'import sinon)
if 'dtab' in kw:
    import csv
    DTAB = {int(r_['graine']): r_ for r_ in csv.DictReader(open(kw['dtab']))}   # [c2] colonnes : graine, delta, et optionnelles eu_ug, sbf_ug (par graine)


def set_delta(row):
    """[20 c1] fixe delta pour le tirage courant (dtab) : DTHR global, THF en place, VERT['dthr'] ; [c2] EU, SBF si colonnes eu_ug / sbf_ug."""
    global DTHR, EU, SBF
    EU = float(row['eu_ug'] if row.get('eu_ug') not in (None, '') else kw.get('eu_ug', 0.0)) * 9.80665e-6   # case vide : valeur de la ligne de commande (pas de fuite entre graines)
    v_ = row.get('sbf_ug') if row.get('sbf_ug') not in (None, '') else kw.get('sbf_ug'); SBF = None if v_ is None else float(v_) * 9.80665e-6
    DTHR = float(row['delta']); THF[:] = np.r_[(1.0 - DTHR) * np.ones(3), (1.0 - DTHR) if DMF else 1.0]
    if VERT is not None: VERT['dthr'] = DTHR


DHAT = int(kw.get('dhat', 0)); DHG = float(kw.get('dhg', 0.5)); DH = [0.0]; DHT = []
DH0 = float(kw.get('dh0', 0.0)); DHM = float(kw.get('dhm', 0.0)); DHS = float(kw.get('dhs', 0.005))   # [Ingenieur 19 nov. c2, A'] init., marge ajoutee a delta_hat dans la borne, seuil de replanification SCvx
DHP = [0.0]; DHLOG = []   # [c2] delta_hat utilise par le dernier plan ; journal (j, delta_hat, borne, mode)   # [Ingenieur 19 nov. critique] estimateur de delta par accelerometre, gain DHG
DHFM = kw.get('dhf', 'ema'); DHK = [0.0]; GB = int(kw.get('gb', 0)); GBT = float(kw.get('gbt', 1e-3))   # [Ingenieur 20 nov. c1] seuil |delta_hat - delta_hat du plan| du repli (b) conditionne (1e-3 : code du 19)
DPRI = float(kw.get('dpri', 0.0)); DPK = float(kw.get('dpk', 0.0024)); DPL = [0.0]; PLJ = [0]   # [Ingenieur 20 nov. c1, C2 = PROP_C.md] dhat=4 : reserve actionneur delta_pl (init. dpri, puis min(delta_pl, delta_hat + dpk))   # [Ingenieur 19 nov. c3] filtre de delta_hat : 'ema' (1er ordre, code d'origine) ou 'rls' (moindres carres ponderes ||u||^2, gain >= 0,3) ; gb=1 : repli (b) conditionne
SIGA = np.sqrt(float(kw.get('qa', 2.5e-7)) / 45.0)   # m/s^2 : bruit accelerometre moyenne sur un noeud (meme QA que l'EKF)


def plan_bound(tf):
    """[Ingenieur 19 nov. c2, A'] borne de planification : dhat=2 -> (tf (1-d), 1-d, d), d = min(delta_hat + dhm, 0,2) ; sinon (tf, 1, 0)."""
    if DHAT not in (2, 3, 4): return tf, 1.0, 0.0
    if DHAT == 4:   # [20 c1, C2] borne (1-beta_j)(1-delta_pl) T_max sur la poussee REELLE (commande u/(1-delta_hat)) ; delta_pl_0 = dpri a l'allumage
        if PLJ[0] > 0 and len(DHT) > 0: DPL[0] = float(min(DPL[0], DH[0] + DPK))   # [20 c1, corr. 02:53] pas de mise a jour avant la 1re mesure de delta_hat
        d = DPL[0]; return tf * (1.0 - d), 1.0 - d, d
    d = float(min(DH[0] + DHM, 0.2))
    if DHAT == 3: return min(tf, 1.0 - d), 1.0 - d, d   # [c3, A''] borne min(1-beta_j, 1-delta_hat) T_max
    return tf * (1.0 - d), 1.0 - d, d


def _sv(x):   # [21 c2] etat -> (h m, vz m/s, vh m/s, r_h m) dans le repere du site
    r_s = C @ x[:3] * L; v_s = C @ x[3:6] * L
    return M.hgt(x) * L, float(UHs @ v_s), float(np.linalg.norm(PHs @ v_s)), float(np.linalg.norm(PHs @ r_s))


def _gate(x):   # [21 c2] ecart a la porte (meme formule que gate_err), m et m/s
    return float(np.linalg.norm(C @ x[:3] - M.HG * M.UH) * L), float(np.linalg.norm(C @ x[3:6] + M.VG * M.UH) * L)


def diag_node(j, wj, xt, xh):
    um = ld.T_max / L * np.exp(-xt[6]); h, vz, vh, rh = _sv(xt); he, vze, vhe, rhe = _sv(xh)
    return dict(j=j, h=round(h, 1), vz=round(vz, 3), vh=round(vh, 3), rh=round(rh, 1), e_h=round(h - he, 2), e_vz=round(vz - vze, 4), e_vh=round(vh - vhe, 4),
                thr_cmd=round(float(np.linalg.norm(wcmd(wj, xt)[:3]) / um), 5), thr_real=round(float(np.linalg.norm(wtrue(wj, xt)[:3]) / um), 5),
                thr_plan=round(float(np.linalg.norm(wj[:3]) / um), 5), dh=round(float(DH[0]), 5), TF=round(float(M.TF[0]), 5))


def diag_rec(j, mode, kk, Dj, nuv, failed, X, W, tt, xhj, xt, P, nw, grec, trig):
    """[21 c2] diag=1 : une ligne par replanification. Porte predite en boucle ouverte (plan W execute sans nu) depuis l'estime (modele) et depuis le vrai (poussee reelle)."""
    xe = xhj.copy(); xv = xt.copy()
    for k in range(len(W)):
        xe = prop_est(xe, W[k], tt[k], tt[k + 1]); xv = prop_est(xv, wtrue(W[k], xv), tt[k], tt[k + 1])
    h, vz, vh, rh = _sv(xt); he, vze, vhe, rhe = _sv(xhj); er = (xhj - xt)[:6]
    d = dict(j=j, mode=mode, k=kk, Dj=round(float(Dj), 4), nu=float(nuv) if nuv == nuv else None, sub_fail=bool(failed), trig=trig,
             beta_tf=round(float(1.0 - BPROF[j]) if BPROF is not None else float('nan'), 5), TF=round(float(M.TF[0]), 5), dh=round(float(DH[0]), 5), dhp=round(float(DHP[0]), 5),
             h=round(h, 1), vz=round(vz, 3), vh=round(vh, 3), rh=round(rh, 1), h_est=round(he, 1), vz_est=round(vze, 3), vh_est=round(vhe, 3),
             err_r_m=round(float(np.linalg.norm(er[:3]) * L), 2), err_v=round(float(np.linalg.norm(er[3:]) * L), 4),
             sig_r_m=round(float(np.sqrt(np.trace(P[:3, :3]))), 2) if P is not None else None, sig_v=round(float(np.sqrt(np.trace(P[3:6, 3:6]))), 4) if P is not None else None,
             gate_pred_est=[round(v, 3) for v in _gate(xe)], gate_pred_true=[round(v, 3) for v in _gate(xv)], hmin_plan_m=round(min(M.hgt(x_) for x_ in X) * L, 1),
             varsigma=float(M.gap_win(X, W, nw)), guard=grec, thr_plan_max=round(float(max(np.linalg.norm(W[k, :3]) / (ld.T_max / L * np.exp(-X[k, 6])) for k in range(len(W)))), 5),
             sub=M.LASTSUB[0])
    return d


def wcmd(w, x):
    """[dhat=1] commande moteur u/(1 - delta_hat) (sigma aussi : debit = commande), plafonnee a T_max."""
    if not DHAT: return np.asarray(w, float)
    wc = np.asarray(w, float) / (1.0 - DH[0]); umax = ld.T_max / L * np.exp(-x[6]); nn = np.linalg.norm(wc[:3])
    if nn > umax: wc = wc * umax / nn
    return wc


def dh_update(wc, x, b, bh, rn_):
    """[dhat=1] observation de delta : 1 - <a_mes - b_hat, u_cmd>/|u_cmd|^2, a_mes = poussee reelle + biais + bruit (flux separe) ; filtre du 1er ordre, borne [0 ; 0,2]."""
    a = np.linalg.norm(wc[:3]); umax = ld.T_max / L * np.exp(-x[6])
    if a < (0.01 if DHFM == 'rls' else 0.05) * umax: return
    am = wc[:3] * THF[:3] + Ci @ ((b - bh) + SIGA * rn_.standard_normal(3)) / L
    if EU and EUM in ('both', 'obs'): am = am + eu_vec(wc[:3] * THF[:3])
    d = 1.0 - float(am @ wc[:3]) / a ** 2
    if DHFM == 'rls':   # [c3] RLS pondere w = (||u||/umax)^2 : g = max(w / sum w, 0,3) ; bornes [-0,05 ; 0,10] (DIM_DHAT.md) ; gel apres la porte (phase terminale et filet : pas d'appel)
        w_ = (a / umax) ** 2; DHK[0] += w_; g_ = max(w_ / DHK[0], 0.3 * min(1.0, w_ / 0.25))   # plancher 0,3 aux noeuds >= 50 % de poussee, reduit en proportion de w sinon
        DH[0] = float(np.clip(DH[0] + g_ * (d - DH[0]), -0.05, 0.10)); DHT.append(round(DH[0], 5)); return
    DH[0] = float(np.clip(DH[0] + DHG * (d - DH[0]), 0.0, 0.2)); DHT.append(round(DH[0], 5))


def wtrue(w, x):
    if DHAT: return wcmd(w, x) * THF
    if not DCOMP: return w * THF
    c = 1.0 / (1.0 - DTHR); wc = np.asarray(w, float) * c; umax = ld.T_max / L * np.exp(-x[6]); nn = np.linalg.norm(wc[:3])
    if nn > umax: wc = wc * umax / nn
    return wc * THF
VERT = dict(asc=ASC, abias=ABIAS, aloss=ALOSS, aout=AOUT, dthr=DTHR, dimu=DIMU) if (ASC or ABIAS or ALOSS is not None or AOUT >= 0 or DTHR or DTAB is not None) else None
MU = float(kw.get('mu', 7.211e9))   # m^3/s^2, GM d'Encelade
C = model.C; Ci = np.linalg.inv(C)
# [cycle1 16 nov., Reviewer] BIAIS DE CARTE : erreur constante (par graine) du repere de la carte, vue par la mesure TRN seule.
# coord. carte d'un point = coord. vraies + BMAP ; le site cible est l'origine de la carte (vrai : -BMAP).
SMAP = float(kw.get('smap', 0.0)); SMAPZ = float(kw.get('smapz', 0.0))   # m, sigma par axe horizontal / vertical
UHs = model.r_site / np.linalg.norm(model.r_site); PHs = np.eye(3) - np.outer(UHs, UHs)
BMAP = [np.zeros(3)]
# [cycle4 16 nov., Theoricien] EBIAS=1 : 3 etats de biais de carte (TRN) dans l'EKF (etats 9-11, repere du site, m), marche aleatoire
# de densite QM (m^2/s), P0 = EBS^2 (horizontal, PHs) + EBSZ^2 (vertical) ; TRN : y = r + b_carte ; altimetre non biaise. EBIAS=0 : code d'origine.
EBIAS = int(kw.get('ebias', 0)); NX = 12 if EBIAS else 9
QM = float(kw.get('qm', 1e-6)); EBS = float(kw.get('ebs', 40.0)); EBSZ = float(kw.get('ebsz', 60.0))
BMH = [np.zeros(3)]   # biais de carte estime (b_hat)


def site(x):   # etat modele -> position/vitesse repere du site (m, m/s)
    return C @ x[:3] * L, C @ x[3:6] * L


def prop_est(x, w, t0, t1):
    p = np.exp(x[6]) * np.asarray(w, float)
    sol = solve_ivp(lambda s_, y: model.f(y, p / np.exp(y[6])), (t0, t1), np.asarray(x, float), method='DOP853', rtol=1e-10, atol=1e-12)
    return sol.y[:, -1]


def Phi_Q(xh, dt):
    p = model.r_site + C @ xh[:3] * L; r = np.linalg.norm(p); u = p / r
    G = MU / r ** 3 * (3 * np.outer(u, u) - np.eye(3))
    F = np.zeros((NX, NX)); F[:3, 3:6] = np.eye(3); F[3:6, :3] = G; F[3:6, 6:9] = -np.eye(3)
    Phi = expm(F * dt)
    Qc = np.zeros((NX, NX)); Qc[3:6, 3:6] = QA * np.eye(3); Qc[6:9, 6:9] = QB * np.eye(3)
    if EBIAS: Qc[9:12, 9:12] = QM * np.eye(3)
    # Van Loan
    n = NX; Mv = np.zeros((2 * n, 2 * n)); Mv[:n, :n] = -F; Mv[:n, n:] = Qc; Mv[n:, n:] = F.T
    E = expm(Mv * dt); Qd = E[n:, n:].T @ E[:n, n:]
    return Phi, 0.5 * (Qd + Qd.T)


SUB = int(kw.get('sub', 1)); ALTMAX = int(kw.get('altmax', 0))
# [cycle2 16 nov., Reviewer] BPROF : profil beta par noeud (json, comme la copie du Theoricien, cycle1/theoricien/mc_ekf.py l. 52, 113)
BPROF = {int(k_): float(v_) for k_, v_ in json.load(open(kw['bprof'])).items()} if 'bprof' in kw else None
NO38 = int(kw.get('no38', 0))   # 1 : pas de replanification au noeud N-2 (plan du noeud 36 execute jusqu'a la porte)
# [cycle4 16 nov., Reviewer, Q49] FB38 : regle de repli pre-enregistree (PREREG.txt) : si nu_j > 1e-3 au noeud 38 (fb38=1) ou 36/38 (fb38=2) -> loi P66 (M.terminal) jusqu'au contact
FB38 = int(kw.get('fb38', 0)); FBTH = float(kw.get('fbth', 1e-3))
# [Experimentateur 23 nov. c1, Q99] FBT : trace du filet (instrumentation seule, ne change rien au calcul) ; FBV=1 : filet 'arret vertical d'abord' (POST HOC) :
#   la borne montante azc de l'acceleration verticale nette est relevee a max(azc, FBVK * a_req), a_req = (v_desc^2 - FBV0^2) / (2 max(h - FBVH, 1)) (estime),
#   bornee par T_max (clip existant) ; descente (borne -azc) inchangee. FBV=0 : code d'origine.
FBT = []; FBV = int(kw.get('fbv', 0)); FBVK = float(kw.get('fbvk', 1.5)); FBV0 = float(kw.get('fbv0', 1.0)); FBVH = float(kw.get('fbvh', 20.0))


def MEAS(xt, xh, P, bh, rn):
    h_true = M.hgt(xt) * L; h_est = M.hgt(xh) * L; Hs = []; ys = []; Rs = []
    if h_true < HALT * 1e3:
        p = model.r_site + C @ xh[:3] * L; u = p / np.linalg.norm(p)
        s_ = max(1.0, PALT * max(h_true, 0)) if ALTMAX else 1.0 + PALT * max(h_true, 0)
        nz_ = s_ * rn.standard_normal() + (AOUTK * s_ if CURJ[0] == AOUT else 0.0)
        if not (ALOSS is not None and h_true < ALOSS):
            Hs.append(np.r_[u, np.zeros(NX - 3)]); ys.append((1.0 + ASC) * h_true + ABIAS + nz_ - h_est); Rs.append(s_ ** 2)
    if h_true < HTRN * 1e3:
        rt, _ = site(xt); rh_, _ = site(xh); st_ = max(STRN, PTRN * h_true)
        for a in range(3):
            hh = np.zeros(NX); hh[a] = 1
            if EBIAS: hh[9 + a] = 1
            Hs.append(hh); ys.append(rt[a] + BMAP[0][a] + st_ * rn.standard_normal() - rh_[a] - BMH[0][a]); Rs.append(st_ ** 2)
    if Hs:
        H = np.array(Hs); y = np.array(ys); R = np.diag(Rs)
        K = P @ H.T @ np.linalg.inv(H @ P @ H.T + R); dx = K @ y; I_ = np.eye(NX) - K @ H; P = I_ @ P @ I_.T + K @ R @ K.T
        xh = xh.copy(); xh[:3] += Ci @ dx[:3] / L; xh[3:6] += Ci @ dx[3:6] / L; bh = bh + dx[6:9]
        if EBIAS: BMH[0] = BMH[0] + dx[9:12]
    return xh, P, bh


def terminal_pv(x, t0, eb, dt=0.5, tmax=400.0, kv=0.3, retarget=False, kpos=0.01, vmax=2.0, desc=False, ad=0.05, azc=0.04):
    """[cycle4, Reviewer, fb38=3, POST HOC] P66 + stationnaire a priorite verticale : v_z cmd = 0 tant que |v_h estimee| > 0,2 m/s
    (sous 2 m : -VG), sinon -VG ; saturation : composante verticale (gravite comprise) servie d'abord, horizontale bornee au reste de T_max."""
    UH = M.UH; Pm = np.eye(3) - np.outer(UH, UH); tt = t0; hmin_b = 1e9; h_desc = None; t_hov = 0.0
    for _ in range(int(tmax / dt)):
        xh = x.copy(); xh[:6] += eb
        r_s = C @ xh[:3]; v_s = C @ xh[3:6]
        vdz = M.VG; vhc = np.zeros(3)
        if retarget:
            rhv = Pm @ r_s * L; nr = np.linalg.norm(rhv)
            if nr > 1e-9: vhc = -rhv / nr * (min(kpos * nr, np.sqrt(2 * ad * nr), 10.0) if desc else min(kpos * nr, vmax)) / L
            busy = nr > 20.0 or np.linalg.norm(Pm @ v_s - vhc) * L > 0.2
        else: busy = np.linalg.norm(Pm @ v_s) * L > 0.2
        if busy and UH @ r_s * L >= 2.0 and h_desc is None: vdz = float(np.clip((UH @ r_s * L - 40.0) / 40.0, 0, 2)) / 1e3 if desc else 0.0; t_hov += dt
        elif h_desc is None: h_desc = round(M.hgt(x) * L, 1)
        a_s = kv * (-vdz * UH - v_s + (vhc if h_desc is None else 0 * vhc))
        fn = model.f(np.r_[xh[:6], xh[6]], np.zeros(4))[3:6]
        us = a_s - C @ fn; umax = ld.T_max / L * np.exp(-x[6])          # repere du site (C orthogonale)
        uz = float(UH @ us); uhv = Pm @ us
        uz0 = uz; gz = -float(UH @ (C @ fn)); azu = azc
        if desc and FBV:
            hz = UH @ r_s * L; vzd = -float(UH @ v_s) * L
            if vzd > FBV0: azu = max(azc, FBVK * (vzd ** 2 - FBV0 ** 2) / (2 * max(hz - FBVH, 1.0)))
        if desc: uz = gz + float(np.clip(uz - gz, -azc / 1e3, azu / 1e3))
        uz1 = uz
        uz = float(np.clip(uz, -umax, umax)); hmax = np.sqrt(max(umax ** 2 - uz ** 2, 0.0))
        if np.linalg.norm(uhv) > hmax: uhv = uhv * hmax / np.linalg.norm(uhv)
        u = Ci @ (uz * UH + uhv); nu_ = np.linalg.norm(u)
        u, nu_ = M.tfloor(u, umax)   # [19 c1, Q70] T_min dans le filet
        w = np.r_[u, nu_]; tov_rec(w, x, 't'); p = np.exp(x[6]) * wtrue(w, x)
        if TRACE:   # [23 c1] trace filet (m/s^2, m, m/s) : verite et commande ; p[:3]/exp(x6) = acceleration de poussee reelle (modele)
            vt = C @ x[3:6] * L; ur = C @ (p[:3] / np.exp(x[6])) * 1e3; uc = C @ u * 1e3
            FBT.append([round(tt - t0, 1), round(M.hgt(x) * L, 2), round(float(UH @ vt), 3), round(float(np.linalg.norm(Pm @ vt)), 3), round(float(UH @ v_s) * L, 3),
                        round(uz0 * 1e3, 5), round(uz1 * 1e3, 5), round(float(UH @ uc), 5), round(float(np.linalg.norm(uc)), 5), round(umax * 1e3, 5),
                        round(float(np.linalg.norm(uc)) / (umax * 1e3), 4), round(float(UH @ ur), 5), round(float(np.linalg.norm(ur)), 5), round(gz * 1e3, 5), round(azu * 1.0, 4), int(busy), h_desc is None])
        ev = lambda s_, y: M.hgt(y); ev.terminal = True; ev.direction = -1
        sol = solve_ivp(lambda s_, y: model.f(y, p / np.exp(y[6])), (tt, tt + dt), x, method='DOP853', rtol=1e-10, atol=1e-12, events=ev)
        x = sol.y[:, -1]; tt = sol.t[-1]
        if sol.status == 1:
            v_s = C @ x[3:6]; vz = float(UH @ v_s * L); vh = float(np.linalg.norm(Pm @ v_s) * L); rh = float(np.linalg.norm(Pm @ (C @ x[:3])) * L)
            return x, dict(landed=True, t_term=round(tt - t0, 1), vz=round(vz, 3), vh=round(vh, 3), rh=round(rh, 2), hmin_before=hmin_b, h_desc=h_desc, t_hover=t_hov)
        hmin_b = min(hmin_b, M.hgt(x))
    return x, dict(landed=False, t_term=tmax, vz=np.nan, vh=np.nan, rh=np.nan, hmin_before=hmin_b, h_desc=h_desc, t_hover=t_hov)


def terminal_v(x, t0, eb, dt=0.5, tmax=300.0, kv=0.3, kp=0.02):
    """[Experimentateur 19 nov.] copie de mc_term_TR.terminal (l. 149-171) avec poussee reelle w*THF dans l'integration de la verite (THF = 1 : identique)."""
    UH, VG, HOVER, hgt = M.UH, M.VG, M.HOVER, M.hgt
    P = np.eye(3) - np.outer(UH, UH); tt = t0; hmin_b = 1e9
    for _ in range(int(tmax / dt)):
        xh = x.copy(); xh[:6] += eb
        r_s = model.C @ xh[:3]; v_s = model.C @ xh[3:6]
        vdz = VG
        if HOVER and np.linalg.norm(P @ v_s) * L > 0.2: vdz = 0.0
        if HOVER and UH @ r_s * L < 2.0: vdz = VG
        a_s = kv * (-vdz * UH - v_s) + kp * (-(P @ r_s))
        a_s = a_s + kv * 0
        fn = model.f(np.r_[xh[:6], xh[6]], np.zeros(4))[3:6]
        u = Ci @ a_s - fn; umax = ld.T_max / L * np.exp(-x[6]); nu_ = np.linalg.norm(u)
        if nu_ > umax: u = u * umax / nu_; nu_ = umax
        u, nu_ = M.tfloor(u, umax)   # [19 c1]
        w = np.r_[u, nu_]; tov_rec(w, x, 't'); p = np.exp(x[6]) * wtrue(w, x)
        ev = lambda s_, y: hgt(y); ev.terminal = True; ev.direction = -1
        sol = solve_ivp(lambda s_, y: model.f(y, p / np.exp(y[6])), (tt, tt + dt), x, method='DOP853', rtol=1e-10, atol=1e-12, events=ev)
        x = sol.y[:, -1]; tt = sol.t[-1]
        if sol.status == 1:
            v_s = model.C @ x[3:6]; vz = float(UH @ v_s * L); vh = float(np.linalg.norm(P @ v_s) * L); rh = float(np.linalg.norm(P @ (model.C @ x[:3])) * L)
            return x, dict(landed=True, t_term=round(tt - t0, 1), vz=round(vz, 3), vh=round(vh, 3), rh=round(rh, 2), hmin_before=hmin_b)
        hmin_b = min(hmin_b, hgt(x))
    return x, dict(landed=False, t_term=tmax, vz=np.nan, vh=np.nan, rh=np.nan, hmin_before=hmin_b)


assert np.allclose(C @ C.T, np.eye(3))


def run(i, nom):
    if DTAB is not None: set_delta(DTAB[i])   # [20 c1] KeyError si la graine manque au CSV (voulu)
    seed, scen = M.seed, M.scen; SC = M.SC; kwm = kw
    rng = np.random.default_rng(1000 * seed + i + (0 if scen == 'A' else 500000))
    t = nom['t']; N = len(t) - 1
    xt = nom['xi'].copy(); xt[:3] += SC['sr'] * rng.standard_normal(3); xt[3:6] += SC['sv'] * rng.standard_normal(3)   # meme vrai etat que TR_main
    XT0 = xt.copy()
    d0 = (float(np.linalg.norm(xt[:3] - nom['xi'][:3]) * L), float(np.linalg.norm(xt[3:6] - nom['xi'][3:6]) * L))
    rn = np.random.default_rng(7000000 + 1000 * seed + i)   # flux separe pour la navigation
    RD = np.random.default_rng(11000000 + 1000 * seed + i); DH[0] = 0.0; DHK[0] = 0.0; del DHT[:]; TOVR.update(nb=0, nt=0, rb=0.0, rt=0.0, nb_unc=0, rb_unc=0.0)   # [dhat] flux separe (n'altere pas les autres)
    rm = np.random.default_rng(9000000 + 1000 * seed + i)   # flux separe pour la carte (ne perturbe pas les autres flux : appariement exact smap=0 / smap>0)
    zz = rm.standard_normal(4); BMAP[0] = SMAP * (PHs @ zz[:3]) + SMAPZ * zz[3] * UHs
    TRC = []
    if NAV == 'gm':
        sig = lambda j: (SC['ser0'] + (SC['serf'] - SC['ser0']) * j / (N - 1), SC['sev0'] + (SC['sevf'] - SC['sev0']) * j / (N - 1))
        RHO = 0.9; E = dict(e=None)

        def est(x, j):
            sr, sv = sig(j); s = np.r_[sr * np.ones(3), sv * np.ones(3)]
            if E['e'] is None: e = s * rng.standard_normal(6)
            else: e = RHO * E['e'] * s / E['s'] + np.sqrt(1 - RHO ** 2) * s * rng.standard_normal(6)
            E['e'], E['s'] = e, s; xh = x.copy(); xh[:6] += e; return xh
        xh0 = est(xt, 0)
    else:
        P = np.diag(np.r_[[SER0 ** 2] * 3, [SEV0 ** 2] * 3, [SB ** 2] * 3])
        BMH[0] = np.zeros(3); NEES12 = []; TB_ = []
        if EBIAS:
            P = np.pad(P, ((0, 3), (0, 3))); P[9:12, 9:12] = EBS ** 2 * PHs + EBSZ ** 2 * np.outer(UHs, UHs)
        e0 = np.sqrt(np.diag(P[:9, :9])) * rn.standard_normal(9)      # e = vrai - estime (site, SI)
        b = e0[6:9].copy(); bh = np.zeros(3)
        if SBF is not None: P[6:9, 6:9] = SBF ** 2 * np.eye(3)                 # biais vrai, biais estime
        xh = xt.copy(); xh[:3] -= Ci @ e0[:3] / L; xh[3:6] -= Ci @ e0[3:6] / L
        xh0 = xh.copy(); NEES9 = []; NEES6 = []
    TF = M.TF; BETA = M.BETA; TF[0] = 1.0 - BETA
    EXE = []; del M.GAPS[:]
    del M.GTR[:]; del M.TTR[:]; GD = dict(n_check=0, n_bad=0, a=0, b=0, c=0, c_nodes=0); GPL = []   # [19 c1] garde-fou : compteurs, max varsigma par plan
    DH[0] = DH0; DPL[0] = DPRI; PLJ[0] = 0; DHP[0] = DPRI if DHAT == 4 else (DH0 if DHAT in (2, 3) else 0.0); del DHLOG[:]; NSCV = [0]   # [c2] delta_hat initial (dh0) ; borne d'allumage (1-beta)(1-dh0)
    TF[0], M.DHF[0], _ = plan_bound(1.0 - BETA)   # [c2] dhat=2 : (1-beta)(1-dh0) a l'allumage ; sinon inchange
    tic = time.time()
    M.CTX[0] = 0
    X, W, it0, nu0 = M.scvx(t, xh0, nom['X'], nom['W'], iters=int(kwm.get('it0', 12)))
    replan = set(range(4, N - 3, 4)) | ({N - 2} if not NO38 else set())
    nxt = lambda j: min([q for q in replan if q > j] + [N]) - j   # nombre de commandes executees avant la prochaine replanification

    def guard(j, X, W, x0, Dj=None, prev=None):
        """[19 c1, Q69] refuse d'executer un plan dont max varsigma > gthr sur la fenetre executee ; replis (a) SCvx/RTI prolonge,
        (b) plan precedent (decale) s'il est exact sur la fenetre, (c) projection M.project (declaree)."""
        nw = nxt(j); g0 = M.gap_win(X, W, nw); GD['n_check'] += 1; rec = dict(j=j, g=g0, act=None)
        if g0 > M.GTHR and M.GUARD:
            GD['n_bad'] += 1
            nu_ = np.nan
            if Dj is None: Xa, Wa, _, _ = M.scvx(t, x0, X, W, iters=M.GEXTRA)
            else:
                Xa, Wa = X, W
                for _ in range(M.GEXTRA):
                    st_, Xn_, Wn_, nu_, _ = M.sub(t[j:], x0, Xa, Wa, Dj)
                    if Xn_ is None: break
                    Xa, Wa = Xn_, Wn_
                    if M.gap_win(Xa, Wa, nw) <= M.GTHR and nu_ < 1e-6: break
            if M.gap_win(Xa, Wa, nw) <= M.GTHR:
                X, W = Xa, Wa; GD['a'] += 1; rec['act'] = 'a'
                if GB and Dj is not None: rec['nu_a2'] = float(nu_)   # [c3] nu du plan (a) retenu (pour le repli b conditionne)
            elif prev is not None and M.gap_win(prev[0], prev[1], nw) <= M.GTHR and (not GB or (PNU[0] < 1e-6 and abs(DH[0] - PDH[0]) < GBT)):
                X, W = prev; GD['b'] += 1; rec['act'] = 'b'
                if GB: rec['dnu'] = PNU[0]; rec['ddh'] = round(DH[0] - PDH[0], 5)
            else:
                if GB and prev is not None:   # [c3] (b) refuse (nu ou delta_hat) : (a) prolonge (GEXTRA iterations de plus) puis (c)
                    GD['b_ref'] = GD.get('b_ref', 0) + 1; rec['b_ref'] = dict(nu=PNU[0], ddh=round(DH[0] - PDH[0], 5))
                    nu_ = np.nan
                    for _ in range(M.GEXTRA):
                        st_, Xn_, Wn_, nu_, _ = M.sub(t[j:], x0, Xa, Wa, Dj)
                        if Xn_ is None: break
                        Xa, Wa = Xn_, Wn_
                        if M.gap_win(Xa, Wa, nw) <= M.GTHR and nu_ < 1e-6: break
                    if M.gap_win(Xa, Wa, nw) <= M.GTHR: X, W = Xa, Wa; GD['a2'] = GD.get('a2', 0) + 1; rec['act'] = 'a2'; rec['nu_a2'] = float(nu_); GPL.append(rec); rec['g_after'] = M.gap_win(X, W, nw); return X, W
                W, nm = M.project(X, W, nw); GD['c'] += 1; GD['c_nodes'] += nm; rec['act'] = 'c'
            rec['g_after'] = M.gap_win(X, W, nw)
        GPL.append(rec); return X, W
    PNU = [float(nu0)]; PDH = [DH[0]]; HN = []   # [c3] nu et delta_hat du plan en cours (repli b conditionne) ; altitudes vraies aux noeuds
    X0G = (X.copy(), W.copy()); X, W = guard(0, X, W, xh0)
    fuel_plan0 = float(ld.m0 - np.exp(X[-1, 6]))
    NREL = []   # [21 c3] nurel : (noeud, nu avant liberation, nu apres)
    DGR = []; DGN = []   # [Ingenieur 21 nov. nuit c2] diag=1 : par replanification / par noeud execute (lecture seule)
    NFB = [0]; TRIG = [None]; nfail = 0; nrti = 0; hmin = 1e9; nus = [nu0]; INNOV = []; TREP = []
    for j in range(N):
        if NAV == 'ekf' and j > 0:
            # ---------- mesures au noeud j ----------
            CURJ[0] = j
            if SUB == 1: xh, P, bh = MEAS(xt, xh, P, bh, rn)
            rt, vt = site(xt); rh_, vh_ = site(xh); e = np.r_[rt - rh_, vt - vh_, b - bh]
            NEES9.append(float(e @ np.linalg.solve(P[:9, :9], e))); NEES6.append(float(e[:6] @ np.linalg.solve(P[:6, :6], e[:6])))
            if EBIAS:
                e12 = np.r_[e, BMAP[0] - BMH[0]]; NEES12.append(float(e12 @ np.linalg.solve(P, e12)))
                TB_.append(dict(j=j, bz_hat=round(float(UHs @ BMH[0]), 2), sbz=round(float(np.sqrt(UHs @ P[9:12, 9:12] @ UHs)), 2),
                                bh_hat=round(float(np.linalg.norm(PHs @ BMH[0])), 2), sbh=round(float(np.sqrt(np.trace(PHs @ P[9:12, 9:12] @ PHs) / 2)), 2)))
        if j in replan:
            BREL = int(kwm.get('brel', 0))   # V2 : reserve beta tenue jusqu'au noeud BREL inclus, puis liberee (0)
            TF[0] = (1.0 - BETA if j <= BREL else 1.0) if BREL > 0 else 1.0 - BETA * (1.0 if M.BCONST else (1 - j / N))
            if BPROF is not None: TF[0] = 1.0 - BPROF[j]
            MODE = 'rti'
            if DHAT in (2, 3, 4):   # [c2, A'] ; [20 c1] dhat=4 : C2 ; [c3] dhat=3 : A'' (borne min) borne (1-beta_j)(1-delta_hat)T_max (et T_min (1-delta_hat)) : plan en poussee REELLE, commande u/(1-delta_hat)
                PLJ[0] = j; TF[0], M.DHF[0], dpl = plan_bound(TF[0])
                if abs(dpl - DHP[0]) > DHS: MODE = 'scvx'   # saut de borne > DHS : nominal replanifie (SCvx complet) au lieu de l'iteration RTI
                DHP[0] = dpl; DHLOG.append((j, round(dpl, 5), round(TF[0], 5), MODE))
            xhj = est(xt, j) if NAV == 'gm' else xh.copy()
            xref = X[0].copy(); Xs = X.copy(); Xs[0] = xhj
            innov = float(np.abs((xhj - xref) / Sx).max()); D0 = float(kwm.get('Delta', 0.5)); KAP = float(kwm.get('kappa', 0))
            Dj = max(D0, KAP * innov) if KAP > 0 else D0; INNOV.append(innov); tic_r = time.time(); kk = 0; nuv = np.nan
            Xo, Wo = X.copy(), W.copy()   # plan precedent (decale), pour le repli R2
            M.CTX[0] = j
            KM = int(kwm.get('kmaxl', kwm.get('kmax', 3))) if j >= N - 4 else int(kwm.get('kmax', 3))   # R3 : SCvx (kmaxl iterations) aux 2 dernieres replanifications (36, 38)
            if MODE == 'scvx':   # [c2] nominal replanifie : SCvx converge sur t[j:] depuis le plan courant (meme logique que l'allumage)
                Xn, Wn, kk, nuv = M.scvx(t[j:], xhj, Xs, W, iters=int(kwm.get('it0', 12))); X, W = Xn, Wn; nrti += kk; NSCV[0] += 1; KM = 0
            if DUMPC: CERTD.append(dict(j=j, mode=MODE, t=np.asarray(t[j:], float), xhj=xhj.copy(), Xs=Xs.copy(), W=W.copy(), Dj=float(Dj), TF=float(TF[0]), DHP=float(DHP[0]), DHF=float(M.DHF[0]), DH=float(DH[0])))   # [20 c1]
            for k_ in range(KM):
                st, Xn, Wn, nuv, _ = M.sub(t[j:], xhj, Xs, W, Dj)
                if Xn is None: nfail += 1; break
                X, W = Xn, Wn; Xs = X.copy(); nrti += 1; kk += 1
                if nuv < 1e-6: break
            NUREL = float(kwm.get('nurel', 0))   # [Ingenieur 21 nov. nuit c3] nurel>0 : si nu > nurel apres les KM iterations, la reserve beta_j est LIBEREE
            # pour ce plan (borne min(1-beta_j, 1-d) -> 1-d, d = delta_hat + dhm, comme plan_bound dhat=3) et KM iterations RTI de plus (au moins 3). Defaut 0 : code d'origine.
            if NUREL > 0 and DHAT in (2, 3, 4) and (Xn is None or not (nuv <= NUREL)):
                TF[0] = 1.0 - float(min(DH[0] + DHM, 0.2)); NREL.append((j, None if nuv != nuv else float(nuv)))
                for k_ in range(max(KM, 3)):
                    st, Xn, Wn, nuv, _ = M.sub(t[j:], xhj, Xs, W, Dj)
                    if Xn is None: nfail += 1; break
                    X, W = Xn, Wn; Xs = X.copy(); nrti += 1; kk += 1
                    if nuv < 1e-6: break
                NREL[-1] = NREL[-1] + (None if nuv != nuv else float(nuv),)
            FB = float(kwm.get('fb', 0))
            if FB > 0 and (Xn is None or not (nuv <= FB)): X, W = Xo, Wo; NFB[0] += 1   # R2 : repli sur le plan precedent si commande virtuelle > FB
            nus.append(nuv); TREP.append(time.time() - tic_r)
            fbn = ({N - 2} if FB38 in (1, 3, 4, 5) else {N - 4, N - 2}) if FB38 else set()
            if j in fbn and (Xn is None or not (nuv <= FBTH)): TRIG[0] = j
            if TRIG[0] is None: X, W = guard(j, X, W, xhj, Dj, (Xo, Wo))
            if M.DIAG: DGR.append(diag_rec(j, MODE, kk, Dj, nuv, Xn is None, X, W, t[j:], xhj, xt, P if NAV == 'ekf' else None, nxt(j), GPL[-1] if GPL and GPL[-1]['j'] == j else None, TRIG[0]))
            if GPL and GPL[-1]['act'] in ('b',): pass   # plan precedent conserve : (PNU, PDH) inchanges
            elif GPL and GPL[-1]['act'] == 'c': PNU[0] = np.inf; PDH[0] = DH[0]   # plan projete : non reutilisable en (b)
            else: PNU[0] = float(GPL[-1].get('nu_a2', nuv)) if GPL else float(nuv); PDH[0] = DH[0]   # [19 c1] (si le filet se declenche, le plan n'est pas execute)
            if TRACE:
                er = (xhj - xt)[:6]
                TRC.append(dict(j=j, h_m=round(M.hgt(xt) * L, 1), innov=round(innov, 3), Dj=round(Dj, 3), k=kk, nu=float(nuv) if nuv == nuv else None,
                                err_r_m=round(float(np.linalg.norm(er[:3]) * L), 1), err_v=round(float(np.linalg.norm(er[3:]) * L), 3),
                                ez_m=round(float(UHs @ (C @ er[:3]) * L), 2), evz=round(float(UHs @ (C @ er[3:6]) * L), 3), sz_m=round(float(np.sqrt(UHs @ P[:3,:3] @ UHs)), 2) if NAV == 'ekf' else None))
        if TRIG[0] is not None: break
        wj = W[0].copy()
        if True:   # [19 c1] commande executee (plan) : fraction de poussee ||T||/T_max et ecart de relaxation
            EXE.append((float(np.linalg.norm(wj[:3]) / (ld.T_max / L * np.exp(-xt[6]))), float((wj[3] - np.linalg.norm(wj[:3])) / (ld.T_max / L * np.exp(-xt[6])))))
            if M.DIAG: DGN.append(diag_node(j, wj, xt, xh))
        if NAV == 'ekf' and SUB > 1:   # cadence fine : propagation + mesures toutes les dt/SUB secondes
            ts_ = np.linspace(t[j], t[j + 1], SUB + 1); xs_ = xt
            for q in range(SUB):
                xn_, hs_ = M.step_dense(xs_, wtrue(wj, xs_), ts_[q], ts_[q + 1], ns=12); hmin = min(hmin, hs_)
                dt = ts_[q + 1] - ts_[q]; Phi, Qd = Phi_Q(xh, dt); P = Phi @ P @ Phi.T + Qd
                wm = wj.copy(); wm[:3] = (wtrue(wj, xh)[:3] if DIMU else wj[:3]) + Ci @ (b - bh) / L
                if EU and EUM in ('both', 'mech'): wm[:3] = wm[:3] + eu_vec(wtrue(wj, xs_))
                xh = prop_est(xh, wm, ts_[q], ts_[q + 1])
                nz = np.linalg.cholesky(Qd[:6, :6] + 1e-18 * np.eye(6)) @ rn.standard_normal(6)
                xh[:3] += Ci @ nz[:3] / L; xh[3:6] += Ci @ nz[3:6] / L
                b = b + np.sqrt(QB * dt) * rn.standard_normal(3); xh[6] = xn_[6]; xs_ = xn_
                xh, P, bh = MEAS(xs_, xh, P, bh, rn)
            xt = xs_; X, W = X[1:], W[1:]; continue
        tov_rec(wj, xt, 'b')
        xt_new, hseg = M.step_dense(xt, wtrue(wj, xt), t[j], t[j + 1]); hmin = min(hmin, hseg); HN.append(M.hgt(xt_new))
        if DHAT and NAV == 'ekf': dh_update(wcmd(wj, xt), xt, b, bh, RD)
        if NAV == 'ekf':
            dt = t[j + 1] - t[j]
            Phi, Qd = Phi_Q(xh, dt); P = Phi @ P @ Phi.T + Qd
            wm = wj.copy(); wm[:3] = (wtrue(wj, xh)[:3] if DIMU else wj[:3]) + Ci @ (b - bh) / L        # acceleration de poussee mesuree moins biais estime (km/s^2, modele)
            if EU and EUM in ('both', 'mech'): wm[:3] = wm[:3] + eu_vec(wtrue(wj, xt))
            xh = prop_est(xh, wm, t[j], t[j + 1])
            nz = np.linalg.cholesky(Qd[:6, :6] + 1e-18 * np.eye(6)) @ rn.standard_normal(6)   # bruit accelerometre integre
            xh[:3] += Ci @ nz[:3] / L; xh[3:6] += Ci @ nz[3:6] / L
            b = b + np.sqrt(QB * dt) * rn.standard_normal(3)
            xh[6] = xt_new[6]   # masse connue
        xt = xt_new
        X, W = X[1:], W[1:]
    fuel_brk = float(ld.m0 - np.exp(xt[6]))
    gr = C @ xt[:3] - M.HG * M.UH; gv = C @ xt[3:6] + M.VG * M.UH
    gate_err = (float(np.linalg.norm(gr) * L), float(np.linalg.norm(gv) * L))
    if NAV == 'gm':
        sr, sv = sig(N - 1); eb = np.r_[sr * rng.standard_normal(3), sv * rng.standard_normal(3)]; nav_gate = None
    else:
        eb = (xh - xt)[:6]; nav_gate = dict(r_m=round(float(np.linalg.norm(eb[:3]) * L), 2), v=round(float(np.linalg.norm(eb[3:]) * L), 4),
                                            sig_r_m=round(float(np.sqrt(np.trace(P[:3, :3]))), 2), sig_v=round(float(np.sqrt(np.trace(P[3:6, 3:6]))), 4))
    if TRIG[0] is not None:
        vts = C @ xt[3:6] * L; fbinfo = dict(j=TRIG[0], h_m=round(M.hgt(xt) * L, 1), vz=round(float(UHs @ vts), 3), vh=round(float(np.linalg.norm(PHs @ vts)), 3),
                                             rh_m=round(float(np.linalg.norm(PHs @ (C @ xt[:3] * L))), 1), hmin_m=round(hmin * L, 2))
    if TRIG[0] is not None and FB38 == 3: xt, td = terminal_pv(xt, t[TRIG[0]], eb)
    elif TRIG[0] is not None and FB38 == 5: xt, td = terminal_pv(xt, t[TRIG[0]], eb, tmax=700.0, retarget=True, desc=True)
    elif TRIG[0] is not None and FB38 == 4: xt, td = terminal_pv(xt, t[TRIG[0]], eb, tmax=700.0, retarget=True)
    else: xt, td = terminal_v(xt, t[-1] if TRIG[0] is None else t[TRIG[0]], eb, kp=float(kw.get('kp', 0.02)))   # V1 : kp=0 -> 'atterrir ou l'on est' (amortissement de v_h seul)
    fuel = float(ld.m0 - np.exp(xt[6]))
    vz, vh, rh = td['vz'], td['vh'], td['rh']
    ok = bool(td['landed'] and hmin > 0 and abs(vz) <= 1.5 and vh <= 0.5 and rh < 100 and fuel <= 274.0)
    why = [] if ok else [w for w, c in (('surface_freinage', hmin <= 0), ('pas_pose', not td['landed']), ('vz', abs(vz) > 1.5), ('vh', vh > 0.5), ('rh', rh >= 100), ('ergols', fuel > 274)) if c]
    out = dict(nav=NAV, i=i, ok=ok, why=why, gate_err_m=round(gate_err[0], 2), gate_err_v=round(gate_err[1], 3), fuel=round(fuel, 3), fuel_brk=round(fuel_brk, 3),
               td=td, hmin_cont_m=round(hmin * L, 2), d0_r_m=round(d0[0], 1), d0_v_ms=round(d0[1], 3), e_ign_r_m=round(float(np.linalg.norm((xh0 - XT0)[:3]) * L), 1), e_ign_v=round(float(np.linalg.norm((xh0 - XT0)[3:6]) * L), 3),
               it0=it0, fuel_plan0=round(fuel_plan0, 3), n_rti_fail=nfail, n_rti=nrti, nu_max=float(np.nanmax(nus)), innov_max=round(max(INNOV), 3),
               t_replan_med_s=round(float(np.median(TREP)), 3), nav_gate=nav_gate, n_fallback=NFB[0], cpu=round(time.time() - tic, 1))
    xs_f = C @ xt[:3] * L; bm = BMAP[0]
    out['gate_ez_m'] = round(float(UHs @ (C @ eb[:3]) * L), 2); out['gate_evz'] = round(float(UHs @ (C @ eb[3:6]) * L), 3); out['gate_h_true_m'] = round(M.hgt(xt) * L, 2) if False else None
    out.update(orb=M.ORB, bmap_h_m=round(float(np.linalg.norm(PHs @ bm)), 2), bmap_z_m=round(float(UHs @ bm), 2),
               rh_map_m=round(float(np.linalg.norm(PHs @ (xs_f + bm))), 2))   # distance horizontale au site DE LA CARTE (dans le repere carte)
    if NAV == 'ekf': out.update(nees9=[round(v, 2) for v in NEES9], nees6=[round(v, 2) for v in NEES6])
    if NAV == 'ekf' and EBIAS: out.update(ebias=1, nees12=[round(v, 2) for v in NEES12], btrace=TB_, bz_hat_m=round(float(UHs @ BMH[0]), 2), bh_hat_m=round(float(np.linalg.norm(PHs @ BMH[0])), 2),
                                         bh_err_m=round(float(np.linalg.norm(PHs @ (BMAP[0] - BMH[0]))), 2))
    if FB38: out['fb38'] = fbinfo if TRIG[0] is not None else None
    if TRACE and FBT: out['fbtrace'] = dict(cols=['t', 'h', 'vz', 'vh', 'vz_est', 'uz_kv', 'uz_azc', 'uz_cmd', 'u_cmd', 'umax', 'u_umax', 'uz_reel', 'u_reel', 'gz_est', 'azu', 'busy', 'avant_desc'], rows=list(FBT)); del FBT[:]
    if FBV: out['fbv'] = dict(k=FBVK, v0=FBV0, h=FBVH)
    if TRACE: out['trace'] = TRC
    if M.DIAG: out['diag'] = dict(replan=DGR, nodes=DGN)
    if float(kw.get('nurel', 0)) > 0: out['nurel'] = dict(thr=float(kw['nurel']), rel=NREL)
    if VERT is not None: out['vert'] = dict(VERT)   # [20 c1] copie (VERT peut changer par graine avec dtab ; contenu identique sinon)
    if DHAT == 4: out.update(dpri=DPRI, dpk=DPK, dpl_final=DPL[0])   # [20 c1]
    if GBT != 1e-3: out.update(gbt=GBT)   # [20 c1]
    if EU or DMF: out.update(eu_ug=EU / 9.80665e-6, dmf=DMF)
    if EUM != 'both' or SBF is not None: out.update(eum=EUM, sbf_ug=None if SBF is None else SBF / 9.80665e-6)
    if TOV: out['tov'] = {k_: (round(v_, 5) if isinstance(v_, float) else v_) for k_, v_ in TOVR.items()}
    if GB or M.HSUB or DHFM != 'ema' or DHAT == 3: out.update(gb=GB, hsub=M.HSUB, dhf=DHFM, hmin_nodes_m=round(min(HN) * L, 2) if HN else None)   # [c3] (champs ajoutes seulement si option active)
    if DHAT: out.update(dhat=DHAT, dh_final=DH[0], dh_trace=DHT[::4], dh_all=DHT, dh_plan=DHLOG, n_scvx_replan=NSCV[0], dhg=DHG, dh0=DH0, dhm=DHM)
    # [19 c1, Q69/Q70] champs du garde-fou (les champs d'origine sont inchanges)
    gt = M.GTR
    out.update(guard=M.GUARD, gthr=M.GTHR, tterm=M.TTERM, gd=GD, gplan=[dict(r, g=float('%.3g' % r['g'])) for r in GPL],
               gap_sub_max=max(g[2] for g in gt), gap_sub_n=len(gt), gap_it1_max=max([g[2] for g in gt if g[0] == 0 and g[1] == 0] or [None]),
               gap_scvx0_final=float(M.relax_gap(*X0G).max()),
               gap_exe_max=float(max(e[1] for e in EXE)), thr_exe_min=float(min(e[0] for e in EXE)), n_exe_gap=int(sum(e[1] > M.GTHR for e in EXE)),
               thr_exe_max=float(max(e[0] for e in EXE)),
               thr_term=dict(n=len(M.TTR), min=round(min(M.TTR), 4), max=round(max(M.TTR), 4)) if M.TTR else None)
    if DUMPC:   # [20 c1] un .npz par graine, cles <champ>_<j> ; n'ecrit rien dans le jsonl
        np.savez_compressed(os.path.dirname(os.path.abspath(__file__)) + '/cert_%s_%d.npz' % (kw.get('out', 'E.jsonl').replace('.jsonl', ''), i),
                            **{'%s_%d' % (k_, d_['j']): np.asarray(v_) for d_ in CERTD for k_, v_ in d_.items() if k_ != 'j'})
        del CERTD[:]
    return out


if __name__ == '__main__':
    nom = M.nominal()
    f = open(os.path.dirname(os.path.abspath(__file__)) + '/' + kw.get('out', 'E.jsonl'), 'a')
    i0 = int(kw.get('i0', 0)); ids = [int(s) for s in kw['ids'].split(',')] if 'ids' in kw else range(i0, i0 + int(kw.get('n', 1)))
    for i in ids:
        r = run(i, nom); print(json.dumps(r)[:400], flush=True); f.write(json.dumps(r) + '\n'); f.flush()
