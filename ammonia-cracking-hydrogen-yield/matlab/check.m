% Second calculation. The heat capacity of each gas is added up over the temperature by numerical integration. No toolbox needed.
cp = @(c, T) c(1) + c(2)*T/1e3 + c(3)*(T/1e3).^2 + c(4)*(T/1e3).^3 + c(5)./(T/1e3).^2;   % J/(mol K), NIST Chemistry WebBook
n2 = [28.98641 1.853978 -9.647459 16.63537 0.000117]; h2 = [33.066178 -11.363417 11.432816 -2.772874 -0.158558];
warm = @(c, T) integral(@(x) cp(c, x), 298.15, T)/1000;                                  % kJ/mol
heat = @(T) 1.370 + 0.122 + (45.90 + 0.5*warm(n2, T) + 1.5*warm(h2, T))/17.031;           % MJ per kg of ammonia
inside = 1.5*2.016/17.031; v = [];
for run = [25 100 150 250; 0 0.05 0.10 0.20], v = [v 28*inside*(1 - heat(run(1) + 273.15)/(1 - run(2))/(inside*119.96))]; end
v = [v heat(423.15)/inside/3.6];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
