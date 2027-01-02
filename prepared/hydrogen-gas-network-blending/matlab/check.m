% Second calculation of the homes, hour by hour, for three limits and once without a tank. No toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'weather_2025.csv')); c = textscan(id, '%s %f %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); temp = c{2}; sun = c{3};
assert(numel(sun) == 8760)
h = repmat((0:23)', 365, 1); cold = repelem(max(16 - mean(reshape(temp, 24, []), 1), 0), 24)'.*(h >= 6 & h < 22); hot = double(h >= 6 & h < 23);
use = 35.9/3.6*(250*hot/sum(hot) + 450*cold/sum(cold)); made = min(max(0.86*sun/1000.*(1 - 0.004*(temp + 0.03*sun - 25)), 0), 0.5)*1000/54; v = [];
for run = [0.05 0.1 0.2 0.2; 550 550 550 0]
  part = run(1)*10.8/(run(1)*10.8 + (1 - run(1))*35.9); low = 0; high = 2^17;
  while high - low > 1
    homes = floor((low + high)/2); step = [made; made] - homes*part/33.33*[use; use]; level = 0; full = false;
    for t = 1:17520
      level = max(level + step(t), 0);
      if level > run(2), if t > 8760 && level - run(2) > 1e-9, full = true; break, end, level = run(2); end
    end
    if full, low = homes; else, high = homes; end
  end
  v = [v high];
end
v = [v sum(made) sum(made)*33.33/(sum(use)*part)];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
