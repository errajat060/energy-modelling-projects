% Second calculation. Runs in MATLAB and in GNU Octave, no toolbox needed.
% Every block is counted on its own, hour by hour, in a loop instead of with matrices.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); price = c{2};
assert(numel(price) == 8760)
v = [];
for hydrogen = [4 5 6]
  worth = hydrogen*1000/54; less = 0; more = 0; best = 0; free = 0;
  for b = 1:2190
    d = 0; u = 0;
    for t = 4*b-3:4*b
      if price(t) > worth, d = d + price(t) - worth; else, u = u + worth - price(t); end
    end
    less = less + d; more = more + u; best = best + min(d, u); free = free + (min(d, u) == 0);
  end
  v = [v less/8760 more/8760 best/8760 free/2190];
end
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
