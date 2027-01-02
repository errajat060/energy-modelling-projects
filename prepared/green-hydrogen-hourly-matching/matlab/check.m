% Second calculation. Runs in MATLAB and in GNU Octave, no toolbox needed.
% The contract grows in steps of 1,000 MW, 100 MW and so on, until the hydrogen is enough.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'wind_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); speed = c{2}*1.1^0.14;
assert(numel(speed) == 8760)
wind = 0.88*(speed >= 3 & speed <= 25).*min((speed.^3 - 27)/(12.5^3 - 27), 1);
days = [31 28 31 30 31 30 31 31 30 31 30 31]; m = repelem(1:12, days*24)';
rule = {@(s) sum(min(accumarray(m, s*wind), 2400*days')), @(s) sum(min(s*wind, 100))}; v = [];
for tonnes = [7000 11000]
  for k = 1:2
    s = 0;
    for step = 10.^(3:-1:-7)
      while rule{k}(s + step) < tonnes*54, s = s + step; end
    end
    v = [v s];
  end
end
v = [v rule{2}(v(3))/54];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
