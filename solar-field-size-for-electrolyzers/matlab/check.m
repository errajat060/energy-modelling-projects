% Second calculation. The best ratio is where one more MW of panels costs as much as it brings, found by halving an interval. No toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'weather_2025.csv')); c = textscan(id, '%s %f %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); temp = c{2}; sun = c{3};
assert(numel(sun) == 8760)
pv = max(0.86*sun/1000.*(1 - 0.004*(temp + 0.03*sun - 25)), 0); rent = 0.07/(1 - 1.07^-20); cells = 2e6*(rent + 0.03); panels = 7e5*(rent + 0.015);
hours = @(r) sum(min(r*pv, 1)); eur = @(r) (cells + r*panels)*0.054/hours(r); low = 1; high = 6;
for j = 1:80
  r = (low + high)/2; more = sum(pv(r*pv < 1));                       % hours that one more MW of panels adds
  if more*(cells + r*panels) > panels*hours(r), low = r; else, high = r; end
end
full = 260e6*0.08988*0.054/160; plan = 380/220;
v = [eur(1) eur(plan) eur(r) eur(4) (cells + plan*panels + (full - hours(plan))*80)*0.054/full r];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
