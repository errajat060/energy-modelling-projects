% Second calculation. Runs in MATLAB and in GNU Octave, no toolbox needed.
% For every hour all numbers of running blocks are tried, and the best one is kept.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'wind_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); speed = c{2}*1.2^0.14;
assert(numel(speed) == 8760)
wind = 500*0.88*(speed >= 3 & speed <= 25).*min((speed.^3 - 27)/(11^3 - 27), 1);
ns = [1 2 4 8]; t = zeros(1, 4); stopped = t;
for k = 1:4
  unit = 320/ns(k); best = zeros(8760, 1);
  for on = 1:ns(k)
    x = min(wind, on*unit); x(wind < 0.25*on*unit) = 0; best = max(best, x);
  end
  t(k) = sum(best)/54; stopped(k) = sum(best == 0);
end
v = [t stopped];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
