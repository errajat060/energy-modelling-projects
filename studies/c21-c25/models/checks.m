% Second calculation of C22 to C25 in MATLAB, no toolbox needed. C21 is checked with GAMS and by hand.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, '..', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); price = c{2};
W = readtable(fullfile(here, '..', 'c11-c15', 'data', 'weather_2025.csv'));
sky = struct('wind_ms', W.foggia_wind_ms, 'temp_c', W.foggia_temp_c, 'sun_wm2', W.foggia_sun_wm2);
assert(numel(price) == 8760 && height(W) == 8760)
gasAll = 35 + 56.1*3.6/1000*80;          % EUR per MWh of natural gas with its CO2

% C22: a factory plant that burns only hydrogen
fuel = 81/0.91;  boiler = 59/0.92;  el = 22;
needed = @(h2) (fuel*h2*1000/33.33 - boiler*gasAll)/el;
r.c22_hours_2 = sum(price >= needed(2));
r.c22_hours_3 = sum(price >= needed(3));
% highest hydrogen price for 4,000 hours, found by halving an interval
lo = 0;  hi = 10;
for k = 1:80
    mid = (lo + hi)/2;
    if sum(price >= needed(mid)) >= 4000, lo = mid; else, hi = mid; end
end
r.c22_allowed_4000 = lo;

% C23: heat to split ammonia, with the heat capacities integrated step by step
cp = @(c, T) c(1) + c(2)*T/1e3 + c(3)*(T/1e3).^2 + c(4)*(T/1e3).^3 + c(5)./(T/1e3).^2;   % J/(mol K)
n2 = [28.98641 1.853978 -9.647459 16.63537 0.000117];
h2 = [33.066178 -11.363417 11.432816 -2.772874 -0.158558];
warm = @(c, T) integral(@(x) cp(c, x), 298.15, T)/1000;                                  % kJ/mol
heat = @(T) 1.370 + 0.122 + (45.90 + 0.5*warm(n2, T) + 1.5*warm(h2, T))/17.031;          % MJ per kg of ammonia
inside = 1.5*2.016/17.031;
r.c23_left_ideal = 28*inside*(1 - heat(298.15)/(inside*119.96));
r.c23_left_usual = 28*inside*(1 - heat(423.15)/0.90/(inside*119.96));

% C24: hydrogen for a refinery from wind and sun, hour by hour
v = sky.wind_ms*1.2^0.14;
air = 0.88*min((v.^3 - 27)/(11^3 - 27), 1);  air(v < 3 | v > 25) = 0;
sun = max(0.86*sky.sun_wm2/1000.*(1 - 0.004*(sky.temp_c + 0.03*sky.sun_wm2 - 25)), 0);
made = min(0.5*air/mean(air) + 0.5*sun/mean(sun), 2);
r.c24_no_store = covered(made, 0);
r.c24_day = covered(made, 24);
r.c24_week = covered(made, 168);

% C25: pressure along the pipe as a differential equation, solved from station to station
[r.c25_mw_100, r.c25_room_100] = pipe(100, 4e9/(8760*3600));
[r.c25_mw_200, r.c25_room_200] = pipe(200, 4e9/(8760*3600));

v = [r.c22_hours_2 r.c22_hours_3 r.c22_allowed_4000 r.c23_left_ideal r.c23_left_usual r.c24_no_store r.c24_day r.c24_week r.c25_mw_100 r.c25_mw_200 r.c25_room_100 r.c25_room_200]; fprintf('%.9f ', v); fprintf('\n');
id = fopen(fullfile(here, 'data', 'matlab.json'), 'w'); fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.9f', x), v, 'UniformOutput', false), ', ')); fclose(id);

function share = covered(made, hours)
% Share of a steady need of 1 that is met. The second year starts with what the first one left.
level = 0;
for year = 1:2
    met = 0;
    for m = made.'
        have = level + m;
        use = min(1, have);
        met = met + use;
        level = min(have - use, hours);
    end
end
share = met/numel(made);
end

function [mw1000, room] = pipe(km, flow)
% MW of compressors per 1,000 km, and hours of flow that still fit into 1,000 km of pipe
D = 1.18;  rough = 0.05e-3;  T = 288.15;  p1 = 80e5;  M = 2.016e-3;  B = 14.5e-6;  R = 8.314462618;  kappa = 1.41;
A = pi*D^2/4;
rho = @(p) M*2*p/(R*T)./(1 + sqrt(1 + 4*B*p/(R*T)));
Re = 4*flow/(pi*D*8.75e-6);
f = fzero(@(f) 1/sqrt(f) + 2*log10(rough/(3.71*D) + 2.51/(Re*sqrt(f))), [0.002 0.1]);
slope = @(~, y) [-f*(flow/A)^2/(2*D*rho(y(1))); A*rho(y(1))];      % pressure, and kg of gas in the pipe
[~, y] = ode45(slope, [0 km*1000], [p1; 0], odeset('RelTol', 1e-10, 'AbsTol', 1e-4));
p2 = y(end, 1);
z = (p2/rho(p2) + p1/rho(p1))/2*M/(R*T);
mw = flow/M*kappa/(kappa - 1)*z*R*T*((p1/p2)^((kappa - 1)/kappa) - 1)/(0.80*0.95)/1e6;
mw1000 = mw*1000/km;
room = (A*km*1000*rho(p1) - y(end, 2))*1000/km/flow/3600;
end
