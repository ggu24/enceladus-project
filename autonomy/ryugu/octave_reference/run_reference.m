% Fait tourner landing.m (T. Ishizuka), NON MODIFIE, sous Octave, sans MOSEK ni toolboxes.
%
%   TOMOHIRO_CODE=/chemin/vers/matlab_code_Tomohiro octave-cli run_reference.m
%
% Shims de ce dossier : mosekopt (-> CVXPY/Clarabel via mosek_shim_solve.py), ode113 (-> lsode
% en mode Adams, memes tolerances), physconst, optimoptions, onEllipsoid.
% Sortie : octave_result.mat dans le dossier courant (a comparer avec
% python -m autonomy.ryugu.compare_reference octave_result.mat).
% Duree : ~3 min (vs ~5 s pour le port Python).
SHIM_DIR = fileparts(mfilename('fullpath'));
CODE_DIR = getenv('TOMOHIRO_CODE');
setenv('RYUGU_OUT_DIR', pwd);   % landing.m commence par `clear` : on garde le chemin hors workspace
if isempty(CODE_DIR), error('definir TOMOHIRO_CODE (dossier contenant landing.m)'); end
addpath(genpath(fullfile(CODE_DIR, 'functions')));
addpath(SHIM_DIR);
cd(CODE_DIR);
try
  landing
catch err
  % les figures echouent sans affichage : les resultats sont deja calcules a ce stade
  disp(['[run_reference] ' err.message]);
end
cd(getenv('RYUGU_OUT_DIR'));
save('-v7', 'octave_result.mat', 'U_msk_opt', 'X_msk_opt', 'dV_total', 'i_scvx', 'tspan', ...
     'X_opt_acaf', 'Xf', 'Ntcm');
disp('[run_reference] resultats sauves dans octave_result.mat');
