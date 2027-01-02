% Second calculation of the covered share, hour by hour for two years in a row. The second year counts. No toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'weather_2025.csv')); c = textscan(id, '%s %f %f %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); wind = c{2}; temp = c{3}; sun = c{4};
assert(numel(sun) == 8760)
w = wind*1.2^0.14; air = 0.88*(w >= 3 & w <= 25).*min((w.^3 - 27)/(11^3 - 27), 1); pv = max(0.86*sun/1000.*(1 - 0.004*(temp + 0.03*sun - 25)), 0); v = [];
for run = [0.5 0.5 0.5 0.5 1 1 0 0; 0 12 24 168 0 24 0 24]
  made = min(run(1)*pv/mean(pv) + (1 - run(1))*air/mean(air), 2); level = 0; missing = 0;
  for t = 1:17520
    level = level + made(mod(t - 1, 8760) + 1) - 1;
    if level < 0, missing = missing - level*(t > 8760); level = 0; end
    level = min(level, run(2));
  end
  v = [v 1 - missing/8760];
end
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
