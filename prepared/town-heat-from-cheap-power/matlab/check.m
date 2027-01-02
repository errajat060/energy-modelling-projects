% Second calculation. Without a store, every hour simply takes the cheaper of power and gas. This needs no solver.
% With a store, GNU Octave solves two weeks with GLPK and MATLAB with linprog (Optimization Toolbox).
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); price = c{2};
id = fopen(fullfile(here, 'data', 'temperature_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); temp = c{2};
assert(numel(price) == 8760 && numel(temp) == 8760)
cold = max(15 - mean(reshape(temp, 24, []), 1), 0); heat = repelem(20 + 170*cold/max(cold), 24)'; gas = (35 + 56.1*3.6/1000*80)/0.92;
v = sum(heat);
for fee = [0 30]
  x = min(120, heat/0.99).*(price + fee < 0.99*gas); v = [v sum(x.*(price + fee) + (heat - 0.99*x)*gas)];
end
k = 961:1296; n = 336; I = speye(n); Z = sparse(n, n); before = sparse(1:n, [n 1:n-1], 1, n, n);
A = [0.99*I I -I I Z; Z Z -I I I - 0.999*before]; b = [heat(k); zeros(n, 1)]; goal = [price(k); gas*ones(n, 1); zeros(3*n, 1)];
low = zeros(5*n, 1); high = [120*ones(n, 1); 1e4*ones(n, 1); 50*ones(2*n, 1); 600*ones(n, 1)];
if exist('OCTAVE_VERSION', 'builtin')
  [~, z] = glpk(goal, A, b, low, high, repmat('S', 1, 2*n), repmat('C', 1, 5*n), 1);
else
  [~, z] = linprog(goal, [], [], A, b, low, high);
end
v = [v z];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
