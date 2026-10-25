function [T, Y] = ode113(fun, tspan, y0, opts)
% Shim de ode113 (absent d'Octave) : lsode en mode Adams (comme ode113), memes tolerances.
rtol = 3e-14; atol = 1e-20;
if nargin > 3 && ~isempty(opts)
  if ~isempty(odeget(opts, 'RelTol')), rtol = odeget(opts, 'RelTol'); end
  if ~isempty(odeget(opts, 'AbsTol')), atol = odeget(opts, 'AbsTol'); end
end
lsode_options('integration method', 'adams');
lsode_options('relative tolerance', rtol);
lsode_options('absolute tolerance', atol);
lsode_options('step limit', 1000000);
lsode_options('initial step size', 1e-3);
if numel(tspan) == 2
  T = linspace(tspan(1), tspan(2), 11)';   % ode113 renvoie ses pas internes ; ici 10 sous-pas
else
  T = tspan(:);
end
[Y, istate, msg] = lsode(@(y, t) fun(t, y), y0(:), T);
if istate ~= 2
  error('lsode: %s', msg);
end
end
