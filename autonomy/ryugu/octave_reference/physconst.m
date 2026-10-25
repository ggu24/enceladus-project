function v = physconst(name)
% Shim de physconst (Phased Array Toolbox)
if strcmpi(name, 'LightSpeed'), v = 299792458; else, error('physconst: %s', name); end
end
