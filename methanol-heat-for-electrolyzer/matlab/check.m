% Second calculation per kmol of methanol. The heat of the reaction also comes from the heats of formation. No toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); price = c{2};
assert(numel(price) == 8760)
p = mean(price); steam = (35 + 0.0561*3.6*80)/0.92;                % EUR per MWh of power and of steam
water = 3*18.015*(2745.9 - 84)/3.6e6; own = 49.5/3600;             % MWh per kmol of methanol: steam for 3 kmol of hydrogen, heat of the reactor
kg = 3*2.016; t = 1000/32.042;                                     % kg of hydrogen per kmol, kmol per t of methanol
normal = @(p) t*kg*54*p/1000; hot = @(p, heat) t*(kg*40*p/1000 + heat*steam); low = 0; high = 500;
for j = 1:80, x = (low + high)/2; if normal(x) < hot(x, water - own), low = x; else, high = x; end, end
low = 0; high = 500; part = @(p) own/water*hot(p, 0) + (1 - own/water)*normal(p);   % hot only for the steam of the reactor
for j = 1:80, y = (low + high)/2; if part(y) < hot(y, water - own), low = y; else, high = y; end, end
formed = -(-200.94 - 241.826) + (-393.52);                         % kJ/mol: methanol and water against CO2, all gases
v = [normal(p) hot(p, water) hot(p, water - own) own/water x y formed];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
