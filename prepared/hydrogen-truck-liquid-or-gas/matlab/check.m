% Second calculation. The work of the compressor is added up over many small steps of pressure, and two linear equations give the distance. No toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); price = c{2};
assert(numel(price) == 8760)
rate = 0.07/(1 - 1.07^-20) + 0.03; T = 303.15; R = 4.1242; q = 30*(500/30).^((0:3)/3); work = 0;
for i = 1:3   % integral of dp/rho: ideal gas that warms up, plus the term of the real gas
  work = work + integral(@(p) R*T*(p/q(i)).^(0.41/1.41)./p + 5.7e-4*R*T, q(i), q(i + 1), 'RelTol', 1e-11, 'AbsTol', 1e-11)/0.75/0.95/3600;
end
v = work;
for day = [10000 50000]
  liquid = 11*mean(price)/1000 + 50e6*(day/6000)^(log(16)/log(200/6))*rate/(day*365); gas = work*mean(price)/1000 + 0.35;
  for truck = [1000 350], x = [1 -5/3500; 1 -5/truck]\[liquid; gas]; v = [v x(2)]; end
end
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
