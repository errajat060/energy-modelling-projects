% Second calculation. Runs in MATLAB and in GNU Octave, no toolbox needed.
% ode45 follows the pressure along the pipe, and the flow is found by halving the interval.
D = 0.98; L = 100e3; RT = 8.314462618*283.15; M = 2.016e-3; B = 14.3e-6; mu = 8.6e-6; A = pi*D^2/4; v = zeros(1, 3); wall = [0.01 0.05 0.1]*1e-3;
rho = @(p) M*2*p/RT./(1 + sqrt(1 + 4*B*p/RT)); o = odeset('RelTol', 1e-9, 'AbsTol', 1);
for j = 1:3
  a = 50; b = 200;
  for it = 1:40
    m = (a + b)/2; Re = 4*m/(pi*D*mu); f = 0.01;
    for q = 1:60, f = (-2*log10(wall(j)/(3.71*D) + 2.51/(Re*sqrt(f))))^-2; end
    [~, p] = ode45(@(x, p) -f*(m/A)^2/(2*D*rho(max(p, 1e5))), [0 L], 80e5, o);
    if p(end) > 60e5, a = m; else, b = m; end
  end
  v(j) = m;
end
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
