% Second calculation, forward in time. For each hour it keeps the best plan that ends with the plant off and the best one that ends with it on. No toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); price = c{2};
assert(numel(price) == 8760)
v = []; co2 = 56.1*3.6/1000;
for run = [0 0.5 1; 0 4 4]
  part = run(1)*10.8/(run(1)*10.8 + (1 - run(1))*35.9); cost = part*run(2)*1000/33.33 + (1 - part)*(35 + co2*80);
  full = 800*(price - 3) - 800/0.626*cost; small = 240*(price - 3) - 800/0.626*(1/9 + 8/9*0.3)*cost; gain = max(full, small);
  off = [0 0 0]; on = [-inf 0 0];                                  % EUR, hours and starts of both plans
  for t = 1:8760
    a = off + [-48000 0 1]; if on(1) >= a(1), a = on; end
    if on(1) > off(1), off = on; end
    on = a + [gain(t) 1 0];
  end
  if on(1) > off(1), off = on; end
  v = [v off];
end
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
