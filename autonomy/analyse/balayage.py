"""Balayage de paramètres : lance un test de autonomy/tests/ sur une grille de valeurs, plusieurs runs en parallèle.

Un balayage est un dossier autonomy/balayages/<nom>/ avec <nom>.yaml (voir autonomy/balayages/LISEZMOI.md) :

    test: test_auto_scvx              # script lancé à chaque point (autonomy/tests/<test>/<test>.py)
    herite: test_auto_scvx            # config de base (défaut : celle du test)
    config:                           # changements fixes, communs à tous les points (optionnel)
      scvx:
        marge_poussee: 0.05
    balayage:                         # clés « a.b.c » de la config ; {de, a, pas}, {de, a, n} ou une liste
      mission.t_b: {de: 1800, a: 2000, pas: 4}
    combinaison: grille               # grille : toutes les combinaisons ; zip : les listes avancent ensemble
    processus: 8                      # runs en parallèle

Pour chaque point : points/<label>/point.yaml (herite + config + valeurs du point), puis le test lancé avec cette
config ; ses résultats habituels (plan.npz, monte_carlo.npz, png...) et sa sortie (sortie.txt) restent dans ce
dossier. Chaque test écrit resume.json (config.ecrit_resume) : le balayage les rassemble dans
<nom>/balayage.npz et <nom>/resume.csv, puis trace les figures (autonomy/figures/balayage.py).

Lancer depuis la racine du repo :  python -m autonomy.analyse.balayage <nom ou dossier> [--reprendre] [-j 8]
  --reprendre : ne relance pas les points déjà faits avec le même point.yaml (pour prolonger un balayage).
"""
import argparse
import copy
import csv
import itertools
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import numpy as np
import yaml

from autonomy import config

RACINE = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))      # racine du repo
BALAYAGES = os.path.join(RACINE, 'autonomy', 'balayages')
CLES_BALAYAGE = ('test', 'herite', 'config', 'balayage', 'combinaison', 'processus')


def trouve(nom):
    """Dossier et .yaml du balayage : un dossier, un .yaml, ou un nom court cherché dans autonomy/balayages/."""
    if os.path.isdir(nom):
        d = nom
    elif nom.endswith('.yaml') and os.path.exists(nom):
        d = os.path.dirname(nom)
    else:
        d = os.path.join(BALAYAGES, nom)
    d = os.path.abspath(d)
    f = os.path.join(d, os.path.basename(d) + '.yaml')
    if not os.path.exists(f):
        dispo = sorted(n for n in os.listdir(BALAYAGES) if os.path.isdir(os.path.join(BALAYAGES, n)))
        sys.exit('balayage %s introuvable (%s absent) ; disponibles : %s' % (nom, f, ', '.join(dispo)))
    return d, f


def valeurs(cle, spec):
    """Liste des valeurs d'un paramètre : liste explicite, {de, a, pas} (a inclus) ou {de, a, n}."""
    if isinstance(spec, list):
        return spec
    if not isinstance(spec, dict) or not {'de', 'a'} <= set(spec) or len({'pas', 'n'} & set(spec)) != 1:
        raise ValueError('balayage.%s : une liste, {de, a, pas} ou {de, a, n} (reçu %r)' % (cle, spec))
    de, a = spec['de'], spec['a']
    if 'n' in spec:
        v = np.linspace(de, a, int(spec['n']))
    else:
        pas = spec['pas']
        if not pas > 0 or a < de:
            raise ValueError('balayage.%s : il faut pas > 0 et a >= de (reçu %r)' % (cle, spec))
        v = de + pas * np.arange(int(np.floor((a - de) / pas + 1e-9)) + 1)
    entiers = all(isinstance(x, int) for x in (de, a, spec.get('pas', 0))) and 'n' not in spec
    return [int(x) for x in v] if entiers else [round(float(x), 12) for x in v]


def points(B):
    """Liste de dicts {clé: valeur}, un par point."""
    cles = list(B['balayage'])
    listes = [valeurs(k, B['balayage'][k]) for k in cles]
    mode = B.get('combinaison', 'grille')
    if mode == 'grille':
        combis = itertools.product(*listes)
    elif mode == 'zip':
        if len({len(l) for l in listes}) != 1:
            raise ValueError('combinaison zip : toutes les listes doivent avoir la même longueur (%s)'
                             % ', '.join('%s %d' % (k, len(l)) for k, l in zip(cles, listes)))
        combis = zip(*listes)
    else:
        raise ValueError('combinaison = %r : grille ou zip' % mode)
    return cles, listes, [dict(zip(cles, c)) for c in combis]


def label(p):
    """Nom du dossier d'un point : t_b=1840_marge_poussee=0.05 (dernier élément de chaque clé)."""
    return '_'.join('%s=%s' % (k.split('.')[-1], ('%g' % v) if isinstance(v, float) else v) for k, v in p.items())


def config_point(B, p):
    """Contenu de point.yaml : herite + changements fixes + valeurs du point."""
    c = copy.deepcopy(B.get('config') or {})
    for k, v in p.items():
        d = c
        *chemin, fin = k.split('.')
        for x in chemin:
            d = d.setdefault(x, {})
        d[fin] = v
    return dict(herite=B.get('herite') or B['test'], **c)


def lance(test, dossier, f_point, nproc=1):
    """Lance le test sur un point (processus séparé). Renvoie (code de retour, durée, dernière ligne d'erreur)."""
    env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1',
               VECLIB_MAXIMUM_THREADS='1', MPLBACKEND='Agg', PYTHONUNBUFFERED='1',
               AUTONOMY_PROCESSUS=str(max(1, (os.cpu_count() or 2) // nproc)))   # vols Monte Carlo par point
    tic = time.time()
    with open(os.path.join(dossier, 'sortie.txt'), 'w', encoding='utf-8') as fh:
        r = subprocess.run([sys.executable, '-m', 'autonomy.tests.%s.%s' % (test, test), f_point], cwd=RACINE,
                           env=env, stdout=fh, stderr=subprocess.STDOUT)
    duree = time.time() - tic
    msg = ''
    if r.returncode:
        with open(os.path.join(dossier, 'sortie.txt'), encoding='utf-8') as fh:
            lignes = [l.strip() for l in fh if l.strip()]
        msg = lignes[-1] if lignes else 'code %d' % r.returncode
    elif not os.path.exists(os.path.join(dossier, 'resume.json')):
        msg = ('pas de resume.json dans le dossier du point : le test a écrit ailleurs (variante qui force sa propre '
               'config ? mettre test: <test parent> et herite: <variante>)')
    return r.returncode, duree, msg


def main():
    ap = argparse.ArgumentParser(description='Balayage de paramètres sur un test de autonomy/tests/.')
    ap.add_argument('balayage', help='nom (dans autonomy/balayages/), dossier ou .yaml')
    ap.add_argument('--reprendre', action='store_true', help='sauter les points déjà faits (même point.yaml)')
    ap.add_argument('-j', type=int, help='runs en parallèle (écrase « processus » du .yaml)')
    a = ap.parse_args()
    dossier, f = trouve(a.balayage)
    B = config._lit(f)
    inconnues = set(B) - set(CLES_BALAYAGE)
    if inconnues:
        sys.exit('%s : clés inconnues %s (attendu : %s ; les changements de config vont sous « config: »)'
                 % (f, ', '.join(sorted(inconnues)), ', '.join(CLES_BALAYAGE)))
    if not B.get('test') or not B.get('balayage'):
        sys.exit('%s : il faut au moins « test: » et « balayage: »' % f)
    test = B['test']
    if not os.path.exists(os.path.join(config.TESTS, test, test + '.py')):
        sys.exit('test %s introuvable (autonomy/tests/%s/%s.py)' % (test, test, test))
    cles, listes, pts = points(B)
    labels = [label(p) for p in pts]
    if len(set(labels)) != len(labels):
        sys.exit('deux points ont le même nom de dossier : valeurs en double dans le balayage ?')

    # écrit les point.yaml et vérifie chaque config AVANT de lancer quoi que ce soit (faute de frappe, valeur interdite)
    a_faire = []
    for p, lab in zip(pts, labels):
        d = os.path.join(dossier, 'points', lab)
        os.makedirs(d, exist_ok=True)
        f_point = os.path.join(d, 'point.yaml')
        texte = ('# point du balayage %s (écrit par autonomy/analyse/balayage.py, ne pas modifier)\n'
                 % os.path.basename(dossier)) + yaml.safe_dump(config_point(B, p), allow_unicode=True, sort_keys=False)
        deja = (os.path.exists(f_point) and open(f_point, encoding='utf-8').read() == texte
                and os.path.exists(os.path.join(d, 'resume.json')))
        if not (a.reprendre and deja):
            with open(f_point, 'w', encoding='utf-8') as fh:
                fh.write(texte)
            try:
                config.charge(f_point)
            except (KeyError, ValueError, FileNotFoundError) as e:
                sys.exit('point %s : config invalide : %s' % (lab, e))
            for x in ('resume.json',):
                if os.path.exists(os.path.join(d, x)):
                    os.remove(os.path.join(d, x))
            a_faire.append((lab, d, f_point))

    nproc = a.j or int(B.get('processus', max(1, (os.cpu_count() or 2) - 2)))
    print('balayage %s : test %s, %s, %d points (%d à lancer), %d en parallèle'
          % (os.path.basename(dossier), test, ' x '.join('%s (%d)' % (k, len(l)) for k, l in zip(cles, listes)),
             len(pts), len(a_faire), nproc))
    infos = {}
    tic = time.time()
    with ThreadPoolExecutor(nproc) as ex:
        futurs = {ex.submit(lance, test, d, fp, min(nproc, len(a_faire))): lab for lab, d, fp in a_faire}
        for i, fu in enumerate(as_completed(futurs), 1):
            lab = futurs[fu]
            code, duree, msg = infos[lab] = fu.result()
            r = _lit_resume(os.path.join(dossier, 'points', lab))
            court = ' | '.join('%s %s' % (k, ('%.4g' % r[k]) if isinstance(r[k], float) else r[k]) for k in
                               ('statut', 'iterations', 'ergols_kg', 'poussee_max_N', 'succes_pct', 'ecart_p99_m') if k in r)
            print('[%*d/%d] %-28s %5.0f s  %s' % (len(str(len(a_faire))), i, len(a_faire), lab, duree,
                                                 'ÉCHEC : ' + msg if msg else court), flush=True)
    print('terminé en %.0f s' % (time.time() - tic), flush=True)
    rassemble(dossier, test, cles, listes, pts, labels, infos, B.get('combinaison', 'grille'))


def _lit_resume(d):
    f = os.path.join(d, 'resume.json')
    if not os.path.exists(f):
        return {}
    with open(f, encoding='utf-8') as fh:
        return json.load(fh)


def rassemble(dossier, test, cles, listes, pts, labels, infos, mode):
    """balayage.npz + resume.csv à la racine du balayage, puis les figures."""
    res = [_lit_resume(os.path.join(dossier, 'points', lab)) for lab in labels]
    grandeurs = []
    for r in res:                                   # ordre d'apparition, nombres seulement
        grandeurs += [k for k, v in r.items() if not isinstance(v, str) and k not in grandeurs]
    statut = [r.get('statut', 'ok') if r else 'échec' for r in res]
    message = [infos.get(lab, (0, 0, ''))[2] for lab in labels]
    vals = np.array([[r.get(k, np.nan) for k in grandeurs] for r in res], float).reshape(len(res), len(grandeurs))
    P = np.array([[p[k] for k in cles] for p in pts], float)
    np.savez(os.path.join(dossier, 'balayage.npz'), test=test, cles=np.array(cles), params=P,
             combinaison=mode,
             grandeurs=np.array(grandeurs), valeurs=vals, statut=np.array(statut), message=np.array(message),
             labels=np.array(labels), points=np.array([os.path.join('points', l) for l in labels]),
             duree_run_s=np.array([infos.get(lab, (0, np.nan, ''))[1] for lab in labels], float))
    with open(os.path.join(dossier, 'resume.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(cles + ['statut'] + grandeurs + ['message'])
        for p, s, v, m in zip(P, statut, vals, message):
            w.writerow(['%g' % x for x in p] + [s] + ['%.6g' % x for x in v] + [m])
    n_ok = sum(s == 'convergé' or s == 'ok' for s in statut)
    print('%d/%d points réussis ; résultats : %s/balayage.npz et resume.csv' % (n_ok, len(pts), os.path.relpath(dossier)),
          flush=True)
    subprocess.run([sys.executable, '-m', 'autonomy.figures.balayage', dossier], cwd=RACINE)


if __name__ == '__main__':
    main()
