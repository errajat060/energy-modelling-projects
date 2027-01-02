% Second calculation. Every size of the boiler is tried in steps of 1 MW. No toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); price = c{2};
id = fopen(fullfile(here, 'data', 'wind_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); wind = c{2};
assert(numel(price) == 8760 && numel(wind) == 8760)
curve = @(w) 0.88*(w >= 3 & w <= 25).*min((w.^3 - 27)/(12^3 - 27), 1); low = 1; high = 2;
for j = 1:80, k = (low + high)/2; if sum(curve(k*wind)) < 3700, low = k; else, high = k; end, end
sea = curve(k*wind); v = [];
for c = [100 150 200 300], v = [v sum(min(c*sea, 100))/876000]; end
extra = max(200*sea - 100, 0); gas = 35 + 56.1*3.6/1000*80; steam = 0.99/0.92*gas; rent = 150000*(0.07/(1 - 1.07^-20) + 0.03); best = -inf;
for b = 0:100
  s = min(extra, b).*(price < steam); eur = sum(s)*steam + sum((extra - s).*max(price, 0));
  if eur - b*rent > best, best = eur - b*rent; row = [b eur/sum(extra) sum(s)*0.99/0.92*56.1*3.6/1000]; end
end
v = [v sum(extra.*max(price, 0))/sum(extra) row];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
