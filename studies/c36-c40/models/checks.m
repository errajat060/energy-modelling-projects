% Second calculation of C36 to C40. Runs in MATLAB and in GNU Octave, no toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, '..', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); P = c{2};
id = fopen(fullfile(here, '..', 'c11-c15', 'data', 'weather_2025.csv')); c = textscan(id, '%s %f %f %f %f %f %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); land = c{2};
id = fopen(fullfile(here, 'data', 'weather_2025_north_sea.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); sea = c{2};
assert(numel(P) == 8760 && numel(land) == 8760 && numel(sea) == 8760)
rate = 0.07/(1 - 1.07^-20);
power = @(v, rated) 0.88*(v >= 3 & v <= 25).*min((v.^3 - 27)/(rated^3 - 27), 1);
west = 500*power(land*1.2^0.14, 11); off = power(sea*1.1^0.14, 12.5);
% C36: for every hour all numbers of running blocks are tried
t = zeros(1, 2); stopped = t; ns = [1 8];
for k = 1:2
  u = 320/ns(k); best = zeros(8760, 1);
  for on = 1:ns(k), x = min(west, on*u); x(west < 0.25*on*u) = 0; best = max(best, x); end
  t(k) = sum(best)/54; stopped(k) = sum(best == 0);
end
% C37: EUR per MW and hour for the promise to use less, to use more, or the better one in every block
d = reshape(P - 5000/54, 4, []); less = sum(max(d, 0), 1); more = sum(max(-d, 0), 1);
res = [sum(less) sum(more) sum(min(less, more))]/8760; free = mean(min(less, more) == 0);
% C38: MW of wind for 11,000 t, found step by step
days = [31 28 31 30 31 30 31 31 30 31 30 31]; m = repelem(1:12, days*24)'; need = 11000*54;
hourly = @(s) sum(min(s*off, 100)); monthly = @(s) sum(min(accumarray(m, s*off), 2400*days'));
size38 = zeros(1, 2); f = {monthly, hourly};
for k = 1:2
  s = 0; for step = 10.^(3:-1:-7), while f{k}(s + step) < need, s = s + step; end, end
  size38(k) = s;
end
% C39: kWh per kg for three stages, and the distance at which both ways cost the same
b = 5.7e-4; r = 4.1242; T = 303.15; q = 30*(500/30).^((0:3)/3); g = 0.41/1.41;
work = sum(r*T/g*((q(2:4)./q(1:3)).^g - 1) + b*r*T*diff(q))/0.75/0.95/3600;
plant = 30e6*(10000/6000)^(log(49/3)/log(200/6))*(rate + 0.03)/3.65e6;
A = [1 -5/3500; 1 -5/1000]; y = A\[11*mean(P)/1000 + plant; work*mean(P)/1000 + 0.35]; km = y(2);
% C40: EUR/kg saved with 30 MW in the cheapest hours, the cost of 10 MW more, and the value of the oxygen
s = sort(P); now = (sum(s(1:7830)))/7830; later = sum(s(1:5220))/5220;
cheaper = (now - later)*0.054; extra = 1e4*2000*(rate + 0.03)/2.9e6; oxy = 31.998/4.032*0.25*now/1000;
v = [t stopped res free size38 work km cheaper extra oxy]; fprintf('%.9f ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % in MATLAB the numbers are saved and compared by check.py
  id = fopen(fullfile(here, 'data', 'matlab.json'), 'w'); fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.9f', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
