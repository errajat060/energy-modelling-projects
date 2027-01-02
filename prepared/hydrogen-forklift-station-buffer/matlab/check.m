% Second calculation. The store that a plant needs is the largest rise of the missing hydrogen. GNU Octave solves two weeks with GLPK and MATLAB with linprog (Optimization Toolbox).
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); price = c{2};
id = fopen(fullfile(here, 'data', 'generation_2025.csv')); c = textscan(id, '%s %f %f %f %f %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); g1 = c{2}; g2 = c{3}; g3 = c{4}; g4 = c{5}; g5 = c{6};
assert(numel(price) == 8760 && numel(g5) == 8760)
t = (0:8759)'; h = mod(t, 24); part = double(h >= 6 & h < 22) + 2*double(h == 6 | h == 13 | h == 14 | h == 21);
need = 230*25/17*part.*(mod(floor(t/24) + 2, 7) < 5)/24; week = need(121:288); v = max(week)*0.0571;
for store = [50 100 200 400]
  low = mean(week); high = max(week);
  for j = 1:80
    rate = (low + high)/2; missing = [0; cumsum([week; week] - rate)];
    if max(missing - cummin(missing)) > store, low = rate; else, high = rate; end
  end
  v = [v high*0.0571];
end
co2 = 1119*g1 + 860*g2 + 394*g3 + 860*g4; all = g1 + g2 + g3 + g4 + g5;
v = [v sum(co2)/sum(all) sum(need.*co2./all)/sum(need)*0.0571];
n = 336; I = speye(n); D = I - sparse(2:n, 1:n-1, 1, n, n); A = [-I D]; b = -need(1:n); b(1) = b(1) + 150;
goal = [price(1:n)*0.0571; zeros(n, 1)]; low = zeros(2*n, 1); high = [2*mean(week)*ones(n, 1); 300*ones(n, 1)]; low(2*n) = 150; high(2*n) = 150;
if exist('OCTAVE_VERSION', 'builtin')
  [~, z] = glpk(goal, A, b, low, high, repmat('S', 1, numel(b)), repmat('C', 1, numel(goal)), 1);
else
  [~, z] = linprog(goal, [], [], A, b, low, high);
end
v = [v z];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
