% Second calculation. The plant takes the cheapest hours up to a price limit, which is found by halving an interval. No toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); price = c{2};
assert(numel(price) == 8760)
rate = 0.07/(1 - 1.07^-20) + 0.03; need = 2900*54; v = []; power = zeros(1, 4); size = [20 25 30 40];
for i = 1:4
  low = min(price); high = max(price);
  for j = 1:100, x = (low + high)/2; if sum(price <= x)*size(i) < need, low = x; else, high = x; end, end
  below = price < high - 1e-9;                                          % these hours are used in full, the rest comes at the limit price
  power(i) = (sum(price(below))*size(i) + (need - sum(below)*size(i))*high)/need*0.054;
  v = [v power(i) + size(i)*1000*2000*rate/2.9e6];
end
v = [v (power(1) - power(3))*2900/10/rate, 31.998/4.032*0.25*power(1)/54];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
