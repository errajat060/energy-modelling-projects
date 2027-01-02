% Second calculation of C31 to C35. Runs in MATLAB and in GNU Octave, no toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, '..', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); P = c{2};
id = fopen(fullfile(here, '..', 'c26-c30', 'data', 'weather_2025_cottbus.csv')); c = textscan(id, '%s %f %f %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); W = c{2};
assert(numel(P) == 8760 && numel(W) == 8760)
gas = 35 + 56.1*3.6/1000*80; rate = 0.07/(1 - 1.07^-20);
% C31: EUR/kg saved by 500 hours of free power, and the hours that pay for the way through the hydrogen network
[~, order] = sort(W, 'descend'); first = (1:8760)' <= 4000; cheap = @(p) sum(sort(p).*first)/4000;
base = cheap(P); q = P; q(order(1:500)) = min(q(order(1:500)), 0); gain = (base - cheap(q))*54/1000;
need = 2*25*39.4/4000 - 80*rate*54/4000; n = -5; got = -1;
while got < need, n = n + 5; q = P; q(order(1:n)) = min(q(order(1:n)), 0); got = (base - cheap(q))*54/1000; end
% C32: share of the steam from the reactor, and EUR per t of methanol with a hot electrolyzer that uses this heat
h2 = 3*2.016/32.042; steam = h2*18.015/2.016*(2745.9 - 84)/3600; part = 49.5/32.042/3.6/steam; money = h2*40*mean(P) + (1 - part)*steam*gas/0.92;
% C33: smallest tank, found by trying. 200 ships, each up to 7 days late by a fixed pattern; one is 7 days late and the next one is on time
late = mod((1:200)*0.618033988749895, 1)*7; late(1) = 0; late(5) = 7; late(6) = 0; gap = 30000/(600000/365); come = (0:199)*gap + late;
flow = 600000/365; stock = @(k) 30000*(k - 1) - flow*come(k); low = min(arrayfun(stock, 1:200)); high = max(arrayfun(stock, 1:200)) + 30000; tank = high - low;
% C34: hours in which hydrogen is worth making, EUR earned per kW, million EUR of wrong bills, price at which it pays
worth = gas*33.33/54; hours = sum(P < worth); earned = sum(max(worth - P, 0))/1000; less = 0.02*(39.82 - 12.75)/39.82; wrong = 5000*8.76*35/1000*less;
s = sort(P); k = (1:8760)'; line = (2000*(rate + 0.03)*1000 + cumsum(s))./k; j = find(line >= s & [line(1:end-1) <= s(2:end); true], 1); pays = line(j)*54/1000;
% C35: the queue from its balance equations, with room for 150 trucks, and the store from the running sum
minutes = zeros(1, 3); rc = [6 3; 6 4; 3 2];
for x = 1:3
  m = 150; A = zeros(m + 1);
  for i = 0:m-1, A(i+2, i+1) = rc(x, 1); A(i+1, i+2) = 3*min(i + 1, rc(x, 2)); end
  A = A - diag(sum(A, 1)); A(end, :) = 1; p = A \ [zeros(m, 1); 1]; minutes(x) = max((0:m) - rc(x, 2), 0)*p/rc(x, 1)*60;
end
shape = [ones(1, 6) 12*ones(1, 3) 2*ones(1, 7) 12*ones(1, 3) 2*ones(1, 3) 1 1]/100; level = [0 cumsum(2000/24 - 2000*shape)]; store = max(level) - min(level);
v = [gain n part money tank hours earned wrong pays minutes store]; fprintf('%.9f ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % in MATLAB the numbers are saved and compared by check.py
  id = fopen(fullfile(here, 'data', 'matlab.json'), 'w'); fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.9f', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
