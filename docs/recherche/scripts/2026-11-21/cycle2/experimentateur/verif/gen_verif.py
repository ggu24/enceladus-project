"""[Experimentateur c2, 21 nov.] Prepare les tables du plan de verification (aucun tirage MC).
- Graines neuves 2400-2999 : biais VRAI rejoue du flux rn (mc_final_vert2.py l. 263, 279, 283-284 ; seed=1 ; sb=9.80665e-4),
  composante verticale bz = UH.b avec UH=(0,0,-1) (pole Sud), horizontale bh. Regle (ecrite avant) : les 10 premieres graines
  avec bz>100 ug ET bh>150 ug (groupe H), les 10 premieres avec bz<-50 ug (groupe L).
- delta des graines neuves : U[-2 ; +2] % tire par default_rng(20261121) dans l'ordre des graines 2400.. (une valeur par graine examinee).
- VERIF_DELTAS.csv : graines de rejeu (delta de DELTAS_v2.csv) + graines neuves ; VERIF_DELTA0.csv : graines de rejeu avec delta = 0."""
import csv, numpy as np
G = 9.80665e-6; SB = 9.80665e-4; UH = np.array([0, 0, -1.0])
D2 = {int(r['graine']): r['delta'] for r in csv.DictReader(open('/home/claude/enceladus-project/docs/recherche/scripts/2026-11-21/confirmatoire/DELTAS_v2.csv'))}
REJ = [1129, 1169, 1173, 1115, 1148, 1126, 1153, 1132]
ud = np.random.default_rng(20261121); H, Lo, dnew = [], [], {}
for i in range(2400, 3000):
    z = np.random.default_rng(7000000 + 1000 * 1 + i).standard_normal(9); b = SB * z[6:9]
    bz = float(UH @ b) / G; bh = float(np.linalg.norm(b - UH * (UH @ b))) / G; dnew[i] = (round(float(ud.uniform(-0.02, 0.02)), 6), round(bz, 1), round(bh, 1))
    if bz > 100 and bh > 150 and len(H) < 10: H.append(i)
    if bz < -50 and len(Lo) < 10: Lo.append(i)
with open('VERIF_DELTAS.csv', 'w') as f:
    f.write('graine,bloc,delta,bz_ug,bh_ug,groupe\n')
    for i in REJ: f.write(f'{i},rejeu,{D2[i]},,,R\n')
    for i in H: f.write(f'{i},neuve,{dnew[i][0]},{dnew[i][1]},{dnew[i][2]},H\n')
    for i in Lo: f.write(f'{i},neuve,{dnew[i][0]},{dnew[i][1]},{dnew[i][2]},L\n')
with open('VERIF_DELTA0.csv', 'w') as f:
    f.write('graine,bloc,delta\n'); [f.write(f'{i},rejeu0,0.0\n') for i in REJ]
print('H', H, [dnew[i] for i in H]); print('L', Lo, [dnew[i] for i in Lo])
