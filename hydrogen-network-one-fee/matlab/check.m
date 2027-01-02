% Second calculation with the value of all payments in 2025. Each eighth of the network is paid off on its own. No toolbox needed.
years = 2025:2055; cost = zeros(1, 31);
for start = 2025:2032                                              % one eighth of the network, paid off in equal parts until 2055
  live = years >= start; rest = 2375*(2055 - years + 1)/(2055 - start + 1);
  cost = cost + live.*(2375/(2055 - start + 1) + 0.05*rest + 0.015*2375);
end
worth = 1.03.^-(years - 2025); gw = @(full) sum(cost.*worth)/sum(25*min((years - 2025)/(full - 2025), 1).*worth);
v = [gw(2035) gw(2040) gw(2045)]; v = [v 25*v(3)/v(2)];
flow = (25*v(2)*min((years - 2025)/15, 1) - cost).*worth; level = cumsum(flow)./worth; [low, k] = min(level);
v = [v low years(k) max(cost) 2*25*39.4/4000];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
