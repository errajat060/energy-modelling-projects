% Second calculation. The distance between the stations comes from an integral, the best pressure from fminbnd, and ode45 follows the gas along the pipe.
D = 1.18; T = 288.15; M = 2.016e-3; B = 14.5e-6; R = 8.314462618; g = 1.41; A = pi*D^2/4; year = 0.06/(1 - 1.06^-40) + 0.01;
rho = @(p) 2*M*p/(R*T)./(1 + sqrt(1 + 4*B*p/(R*T))); Z = @(p) p./rho(p)*M/(R*T);
v = [];
for mt = 1:4
  q = mt*1e9/(8760*3600); Re = 4*q/(pi*D*8.75e-6);
  f = fzero(@(f) 1/sqrt(f) + 2*log10(0.05e-3/(3.71*D) + 2.51/(Re*sqrt(f))), [0.005 0.05]);
  far = @(p) integral(rho, p, 80e5, 'RelTol', 1e-12)*2*D/(f*(q/A)^2);
  station = @(p) q/M*g/(g - 1)*(Z(p) + Z(80e5))/2*R*T*((80e5/p)^((g - 1)/g) - 1)/0.76/1e6;
  cost = @(bar) (year*(1900*(0.7*0.6 + 0.3*3.4) + 1900e3/far(bar*1e5)*(3.4*station(bar*1e5) + 15))*1e6 + 100*8760*1900e3/far(bar*1e5)*station(bar*1e5))/(q*3600*8760);
  bar = fminbnd(cost, 20, 79, optimset('TolX', 1e-9)); v = [v cost(bar)];
end
[~, p] = ode45(@(x, p) -f*(q/A)^2/(2*D*rho(p)), [0 far(bar*1e5)], 80e5, odeset('RelTol', 1e-10, 'AbsTol', 1));
v = [v p(end)/1e5];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
