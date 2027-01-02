% Second calculation. The battery is followed hour by hour. GNU Octave solves two weeks with GLPK and MATLAB with linprog (Optimization Toolbox).
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'weather_2025.csv')); c = textscan(id, '%s %f %f %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); air = c{2}; temp = c{3}; sun = c{4};
assert(numel(air) == 8760 && numel(sun) == 8760)
s = air*1.2^0.14; wind = 0.88*(s >= 3 & s <= 25).*min((s.^3 - 27)/(11^3 - 27), 1);
pv = max(0.86*sun/1000.*(1 - 0.004*(temp + 0.03*sun - 25)), 0); made = 50*wind/mean(wind) + 50*pv/mean(pv);
v = [];
for job = [1 1.5 2 1; 400 400 400 0]                    % times the energy, MWh of the battery
  supply = job(1)*made; level = job(2)/2;
  for year = 1:2
    total = 0;
    for k = 1:8760
      gap = 100 - supply(k);
      if gap < 0
        level = min(job(2), level + 0.9*min(-gap, 100));
      else
        out = min(gap, level); level = level - out; total = total + gap - out;
      end
    end
  end
  v = [v total];
end
sums = [0; cumsum(made)]; [~, first] = min(sums(337:end) - sums(1:end-336)); x = made(first:first + 335);
n = 336; I = speye(n); Z = sparse(n, n); before = sparse(1:n, [n 1:n-1], 1, n, n);
A = [-I I Z ones(n, 1); -0.9*I I I - before sparse(n, 1)]; b = [100 - x; zeros(n, 1)]; goal = [zeros(3*n, 1); 1];
low = zeros(3*n + 1, 1); high = [100*ones(2*n, 1); 400*ones(n, 1); 1e4];
if exist('OCTAVE_VERSION', 'builtin')
  [~, z] = glpk(goal, A, b, low, high, [repmat('L', 1, n) repmat('S', 1, n)], repmat('C', 1, 3*n + 1), 1);
else
  [~, z] = linprog(goal, -A(1:n, :), -b(1:n), A(n+1:end, :), b(n+1:end), low, high);
end
v = [v z];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
