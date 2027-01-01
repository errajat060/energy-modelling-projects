% Second calculation of C11 to C15. Runs in MATLAB and in GNU Octave, no toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, '..', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); P = c{2};
id = fopen(fullfile(here, 'data', 'weather_2025.csv')); c = textscan(id, '%s %f %f %f %f %f %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); W = [c{2:7}];
id = fopen(fullfile(here, 'data', 'generation_2025.csv')); c = textscan(id, '%s %f %f %f %f %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); G = [c{2:6}];
assert(numel(P) == 8760 && all(size(W) == [8760 6]) && all(size(G) == [8760 5]))
a = 0.07/(1 - 1.07^-20); kwh = 54;
% C11: hydrogen price at which electrolyzers earn as much as an electric boiler, 20 EUR/MWh of fees, by halving the interval
heat = 0.99/0.92*(35 + 56.1*3.6/1000*80); goal = sum(max(heat - P - 20, 0)) - 150000*(a + 0.03); lo = 0; hi = 60;
for j = 1:80
  h = (lo + hi)/2;
  if sum(max(h*1000/kwh - P - 20, 0)) - 2e6*(a + 0.03) < goal, lo = h; else, hi = h; end
end
% C12: smallest plant for a store of 200 kg, and g of CO2 per kWh over the year
t = (0:8759)'; day = mod(floor(t/24) + 2, 7); hour = mod(t, 24);
w = double(hour >= 6 & hour < 22) + 2*double(hour == 6 | hour == 13 | hour == 14 | hour == 21); use = 230*25/17*w.*(day < 5)/24;
week = use(121:288); lo2 = mean(week); hi2 = max(week);
for j = 1:80
  r = (lo2 + hi2)/2; short = 0; top = 0;
  for u = [week; week]', short = max(0, short + u - r); top = max(top, short); end
  if top > 200, lo2 = r; else, hi2 = r; end
end
mix = sum(G(:, 1:4)*[1119; 860; 394; 860])/sum(G(:));
% C13: share of a steady load that wind power covers in the same hour, without and with a battery for 4 hours
curve = @(v, rated) 0.88*(v >= 3 & v <= 25).*min((v.^3 - 27)/(rated^3 - 27), 1);
x = 140*curve(W(:, 1)*1.64^0.14, 11); L = mean(x); cap = 4*L; level = 0; got = 0;
for k = 1:8760
  gap = x(k) - L;
  if gap > 0, level = level + 0.88*min([gap, cap/4, (cap - level)/0.88]); else, d = min([-gap, cap/4, level]); level = level - d; got = got + d; end
end
direct = sum(min(x, L))/(8760*L); match = direct + got/(8760*L);
% C14: wind speed that gives the real full hours, then the hours of 500 MW of electrolyzers in front of the full line with twice the plants
Wi = 3106.6 + 1496.3 + 406.9; So = 3312.7 + 503.6 + 206; real = (6463.7 + 3239.1 + 769.8)*1000/Wi; lo3 = 1; hi3 = 2;
for j = 1:80
  k = (lo3 + hi3)/2;
  if sum(curve(k*W(:, 2), 12)) < real, lo3 = k; else, hi3 = k; end
end
panel = @(s, c) max(0.86*s/1000.*(1 - 0.004*(c + 0.03*s - 25)), 0);
pv = panel(W(:, 4), W(:, 3)); roofs = (4193.3 + 573 + 232.9)*1000/So/sum(pv);
need = (17809 + 3107 + 1411)/8.76*(0.85 + 0.3*(hour >= 8 & hour < 20));
stuck = max(2*(Wi*curve(k*W(:, 2), 12) + roofs*So*pv) - need - 4000, 0); south = sum(min(stuck, 500))/500;
% C15: costs of hydrogen from solar power alone with the published ratio, and the best ratio in steps of 0.001
b = panel(W(:, 6), W(:, 5)); cost = @(q) (2e6*(a + 0.03) + 7e5*(a + 0.015)*q)*kwh/1000/sum(min(q*b, 1));
all_costs = arrayfun(cost, 1:0.001:4); best = min(all_costs);
v = [h r*57.1/1000 mix direct match south cost(380/220) best]; fprintf('%.9f ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % in MATLAB the numbers are saved and compared by check.py
  id = fopen(fullfile(here, 'data', 'matlab.json'), 'w'); fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.9f', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
