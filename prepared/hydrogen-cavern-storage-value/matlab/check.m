% Second calculation. GNU Octave solves the linear program of two weeks with GLPK, MATLAB with linprog (Optimization Toolbox).
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); all = c{2};
assert(numel(all) == 8760)
p = all(4201:4536); n = 336; top = 500/54; need = top/2; store = 500; I = speye(n); Z = sparse(n, n);
step = I - spdiags(ones(n, 1), -1, n, n);                       % level now minus level before
A = [I -I I Z; Z -0.99*I I step]; b = [need*ones(n, 1); store/2; zeros(n-1, 1)];
goal = [54*p; 1.5*p + 1e-3; zeros(2*n, 1)];                     % made, into, taken, level
low = zeros(4*n, 1); low(end) = store/2; high = [top*ones(2*n, 1); need*ones(n, 1); store*ones(n, 1)];
if exist('OCTAVE_VERSION', 'builtin')
  [~, z] = glpk(goal, A, b, low, high, repmat('S', 1, 2*n), repmat('C', 1, 4*n), 1);
else
  [~, z] = linprog(goal, [], [], A, b, low, high);
end
share = 0.07/(1 - 1.07^-20) + 0.03;
v = [z 54*mean(all)/1000 250e3*2000*share 3.66*33.33*share];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
