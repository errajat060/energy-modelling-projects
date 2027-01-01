% Second calculation of C16 to C20. Runs in MATLAB and in GNU Octave, no toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, '..', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); P = c{2};
id = fopen(fullfile(here, 'data', 'weather_2025.csv')); c = textscan(id, '%s %f %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); W = [c{2:3}];
id = fopen(fullfile(here, '..', 'c11-c15', 'data', 'weather_2025.csv')); c = textscan(id, '%s %f %f %f %f %f %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); land = c{2};
assert(numel(P) == 8760 && all(size(W) == [8760 2]) && numel(land) == 8760)
kwh = 54; co2 = 56.1*3.6/1000; h = mod((0:8759)', 24);
% C16: power costs without a store
none = kwh*mean(P)/1000;
% C17: the account as a sum of present values, so that the answer needs no search
n = 31; add = [repmat(19e9/8, 8, 1); zeros(n-8, 1)]; rest = 0; cost = zeros(n, 1);
for y = 1:n, rest = rest + add(y); off = rest/(n-y+1); cost(y) = off + 0.05*rest + 0.015*sum(add(1:y)); rest = rest - off; end
d = 1.03.^-(1:n)'; steps = @(full) min((0:n-1)'/(full-2025), 1);
gw = sum(d.*cost)/sum(d.*steps(2040))/25e6; late = sum(d.*cost)/(gw*1e6*sum(d.*steps(2045)));
% C18: share covered by 200 MW of wind power, and EUR per MWh of surplus with the best boiler
curve = @(v) 0.88*(v >= 3 & v <= 25).*min((v.^3 - 27)/(12^3 - 27), 1); lo = 1; hi = 2;
for j = 1:80, k = (lo + hi)/2; if sum(curve(k*land)) < 3700, lo = k; else, hi = k; end, end
made = 200*curve(k*land); cover = sum(min(made, 100))/876000; extra = max(made - 100, 0); st = 0.99/0.92*(35 + co2*80); fix = 150000*(0.07/(1 - 1.07^-20) + 0.03);
best = -inf;
for b = 0:100
  s = min(extra, b).*(P < st); e = sum(s)*st + sum((extra - s).*max(P, 0));
  if e - b*fix > best, best = e - b*fix; money = e/sum(extra); end
end
% C19: fewest homes for 20 % hydrogen by volume, by halving the interval
T = reshape(W(:, 1), 24, []); cold = kron(max(16 - mean(T)', 0), ones(24, 1)).*(h >= 6 & h < 22); hot = double(h >= 6 & h < 23);
use = 35.9/3.6*(250*hot/sum(hot) + 450*cold/sum(cold)); part = 0.2*10.8/(0.2*10.8 + 0.8*35.9);
pv = max(0.86*W(:, 2)/1000.*(1 - 0.004*(W(:, 1) + 0.03*W(:, 2) - 25)), 0); m = min(pv, 0.5)*1000/kwh; lo2 = 1; hi2 = 40000;
while hi2 - lo2 > 1
  q = floor((lo2 + hi2)/2); room = q*use*part/33.33; level = 0; lost = 0;
  for r = 1:2, for t = 1:8760
    level = level + m(t); level = level - min(level, room(t));
    if level > 550, lost = lost + (level - 550)*(r == 2); level = 550; end
  end, end
  if lost <= 1e-9, hi2 = q; else, lo2 = q; end
end
% C20: profit of the gas turbine in 2025, with natural gas and with half hydrogen at 4 EUR/kg, forward in time
mix = 0.5*10.8/(0.5*10.8 + 0.5*35.9); gas = 35 + co2*80; costs = [gas, mix*4000/33.33 + (1 - mix)*gas]; profit = [0 0];
for j = 1:2
  off = 0; on = -inf;
  for t = 1:8760
    g = max(800*[0.3 1]*(P(t) - 3) - costs(j)*800/0.626*(1/9 + 8/9*[0.3 1]));
    new = max(on, off - 48000) + g; off = max(off, on); on = new;
  end
  profit(j) = max(on, off);
end
v = [none gw late cover money hi2 profit]; fprintf('%.9f ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % in MATLAB the numbers are saved and compared by check.py
  id = fopen(fullfile(here, 'data', 'matlab.json'), 'w'); fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.9f', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
