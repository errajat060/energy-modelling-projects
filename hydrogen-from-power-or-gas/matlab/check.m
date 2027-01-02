% Second calculation. It starts from one mole of methane and finds the equal prices by halving an interval. No toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); price = c{2};
assert(numel(price) == 8760)
heat = 16.043*50.03/3600;                                          % kWh in one mole of methane, and 4*1.008 g of hydrogen in it
pgas = 1000*heat/(4*1.008)/0.9; co2gas = 0.0561*3.6;               % kWh of gas per kg of hydrogen, kg of CO2 per kWh of gas
electro = @(p) 54*p/1000; pyro = @(p, use) (use*p + pgas*35)/1000; reform = 44.5*(35 + 80*co2gas)/1000;
v = [electro(80) pyro(80, 10.8) reform 54*0.344 10.8*0.344 44.5*co2gas]; equal = [0 0]; uses = [10.8 39];
for k = 1:2
  low = 0; high = 1000;
  for j = 1:80, p = (low + high)/2; if electro(p) < pyro(p, uses(k)), low = p; else, high = p; end, end
  equal(k) = p;
end
v = [v equal(1) sum(price < equal(1)) equal(2) 1000*44.5*co2gas/54];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
