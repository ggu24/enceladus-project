function [r, res] = mosekopt(cmd, prob)
% Shim de MOSEK pour faire tourner landing.m sans MOSEK : le probleme (format mosekopt :
% c, a, blc, buc, blx, bux, f, g, cones) est resolu par CVXPY/Clarabel via mosek_shim_solve.py.
r = 0;
res.symbcon.MSK_CT_QUAD = 0;
if nargin < 2 || isempty(strfind(cmd, 'minimize'))
  return
end
d = fileparts(mfilename('fullpath'));
fin = [tempname() '.mat'];
fout = [tempname() '.mat'];
c = prob.c; a = prob.a; blc = prob.blc; buc = prob.buc; blx = prob.blx; bux = prob.bux;
f = prob.f; g = prob.g; cones = prob.cones;
save('-v7', fin, 'c', 'a', 'blc', 'buc', 'blx', 'bux', 'f', 'g', 'cones');
st = system(sprintf('python3 -I %s %s %s', fullfile(d, 'mosek_shim_solve.py'), fin, fout));
if st ~= 0
  error('mosekopt shim: echec du solveur python');
end
S = load(fout);
res.sol.itr.xx = S.xx(:);
res.sol.itr.prosta = S.prosta;
res.sol.itr.pobjval = S.pobjval;
delete(fin); delete(fout);
end
