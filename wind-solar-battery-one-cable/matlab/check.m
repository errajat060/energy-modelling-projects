% Second calculation of the cable and the battery, hour by hour. No toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'weather_2025.csv')); c = textscan(id, '%s %f %f %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); speed = c{2}; temp = c{3}; sun = c{4};
assert(numel(sun) == 8760)
w = speed*1.2^0.14; air = 0.88*(w >= 3 & w <= 25).*min((w.^3 - 27)/(11^3 - 27), 1); light = max(0.86*sun/1000.*(1 - 0.004*(temp + 0.03*sun - 25)), 0);
none = []; with = [];
for size_ = [1 1.5 2]
  power = size_*(1000*air + 1500*light); gap = power - 1000; none = [none sum(max(gap, 0))/sum(power)]; level = 0; rest = zeros(8760, 1);
  for t = 1:8760
    if gap(t) > 0, x = min([gap(t) 400 (1600 - level)/0.9]); level = level + 0.9*x; rest(t) = gap(t) - x; else, level = level - min([-gap(t) 400 level]); end
  end
  with = [with sum(rest)/sum(power)];
end
v = [none with sum(max(rest - 100, 0))/sum(power) sum(min(rest, 100))/100 sum(max(2000*air - 1000, 0))/sum(2000*air)];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
