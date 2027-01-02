% Second calculation. The best load of every hour is found by narrowing an interval (golden section), without the formula of model.py. No toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); price = c{2};
assert(numel(price) == 8760)
volt = @(x) 1.5 + 0.4*x; power = @(x) x.*(26.59*volt(x) + 2) + 2; full = 280/power(1); wear = 500*280000/(0.1*1.9/4.8e-6);   % t/h, EUR per running hour
v = [];
for x = [0.3 0.5 0.75 1], v = [v (60*power(x)*full + wear)/(1000*full*x)]; end
gain = @(x) full*(6000*x - price.*power(x)) - wear; low = 0.1*ones(8760, 1); high = ones(8760, 1); q = (sqrt(5) - 1)/2;
for j = 1:70
  a = high - q*(high - low); b = low + q*(high - low); up = gain(a) < gain(b); low(up) = a(up); high(~up) = b(~up);
end
x = (low + high)/2; on = gain(x) > 0; v = [v sum(max(gain(x), 0)) sum(on) sum(on & x < 1 - 1e-6)];
for value = [6000 4000], v = [v sum(max(full*value - price*280 - wear, 0))]; end
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
