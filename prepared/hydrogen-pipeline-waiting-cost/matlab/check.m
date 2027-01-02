% Second calculation. The years of waiting are the zero of the cost difference, and interest is integrated over time.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, 'data', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); price = c{2}; assert(numel(price) == 8760)
build = 54/8760*2000; run = 54*mean(price)/1000 + 0.03*build; tol = optimset('TolX', 1e-12);
worth = @(a, b) integral(@(t) 1.07.^(-t), a, b, 'RelTol', 1e-12);   % EUR today for 1 EUR per year
road = @(eur, t) eur*worth(0, t) + 5*worth(t, 20); own = @(t) build + run*worth(0, t) + min(run, 5)*worth(t, 20);
v = [];
for eur = [7 8 9 11], v = [v fzero(@(t) own(t) - road(eur, t), [0.01 19.9], tol)]; end
v = [v road(9, 8) own(8)];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
