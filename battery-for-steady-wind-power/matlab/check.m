% Second calculation of the battery, hour by hour. It counts the power that is still missing. No toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); price = c{2};
id = fopen(fullfile(here, 'data', 'wind_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); wind = c{2};
assert(numel(price) == 8760 && numel(wind) == 8760)
w = wind*1.64^0.14; power = 140*0.88*(w >= 3 & w <= 25).*min((w.^3 - 27)/(11^3 - 27), 1); need = mean(power); v = [];
for hours = [0 4 12 48]
  size_ = hours*need; level = 0; missing = 0;
  for t = 1:8760
    gap = power(t) - need;
    if gap > 0, level = min(level + 0.88*min(gap, size_/4), size_); else, x = min([-gap size_/4 level]); level = level - x; missing = missing - gap - x; end
  end
  v = [v 1 - missing/(8760*need)];
  if hours == 4, eur = 110*1000*size_*(0.07/(1 - 1.07^-20) + 0.015)/(sum(max(need - power, 0)) - missing); end
end
extra = max(power - need, 0); v = [v eur sum(extra.*price)/sum(extra)];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
