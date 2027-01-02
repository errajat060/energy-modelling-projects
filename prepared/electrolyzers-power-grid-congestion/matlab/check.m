% Second calculation, written separately: the site factor by halving an interval, the growth for 2,000 hours with fzero.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'weather_2025.csv')); c = textscan(id, '%s %f %f %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); air = c{2}; temp = c{3}; sun = c{4};
assert(numel(air) == 8760 && numel(sun) == 8760)
hour = mod((0:8759)', 24); need = (17809 + 3107 + 1411)/8.76*(0.85 + 0.3*(hour >= 8 & hour < 20));
W = 3106.6 + 1496.3 + 406.9; S = 3312.7 + 503.6 + 206; real = (6463.7 + 3239.1 + 769.8)*1000/W;
curve = @(s) 0.88*(s >= 3 & s <= 25).*min((s.^3 - 27)/(12^3 - 27), 1);
low = 1; high = 2;
for j = 1:80
  k = (low + high)/2;
  if sum(curve(k*air)) < real, low = k; else, high = k; end
end
pv = max(0.86*sun/1000.*(1 - 0.004*(temp + 0.03*sun - 25)), 0); pv = pv*(4193.3 + 573 + 232.9)*1000/S/sum(pv);
over = @(g, line) max(g*(W*curve(k*air) + S*pv) - need - line, 0); hours = @(g) sum(min(over(g, 4000), 500))/500;
v = [hours(2) hours(3) hours(4) sum(over(2, 4000))/1e6 sum(over(2, 4600))/1e6 fzero(@(g) hours(g) - 2000, [1.5 4], optimset('TolX', 1e-12))];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
