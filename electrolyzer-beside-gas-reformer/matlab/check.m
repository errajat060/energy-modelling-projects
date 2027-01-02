% Second calculation. If the reformer can change at once, every hour stands alone. For two weeks, GNU Octave uses GLPK and MATLAB linprog (Optimization Toolbox).
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); price = c{2};
assert(numel(price) == 8760)
route = 44.5*(35 + 56.1*3.6/1000*80); gain = route - 54*price; v = [sum(gain > 0) sum(max(gain, 0))];
n = 336; goal = -gain(2905:3240); D = sparse([1:n-1 1:n-1], [1:n-1 2:n], [-ones(1, n-1) ones(1, n-1)], n-1, n); A = [D; -D]; low = zeros(n, 1); high = ones(n, 1);
for ramp = [0.1 0.05 0.02 0.01]
  b = 3*ramp*ones(2*n - 2, 1);
  if exist('OCTAVE_VERSION', 'builtin')
    [~, z] = glpk(goal, A, b, low, high, repmat('U', 1, 2*n - 2), repmat('C', 1, n), 1);
  else
    [~, z] = linprog(goal, A, b, [], [], low, high);
  end
  v = [v -z];
end
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
