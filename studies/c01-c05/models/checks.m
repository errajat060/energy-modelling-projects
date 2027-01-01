% Second calculation of C02, C03, C04 and C05. Runs in MATLAB and in GNU Octave, no toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, '..', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); P = c{2};
assert(numel(P) == 8760)
% C02: best load of every hour by trying 9,001 loads, no formula for the optimum
kg = 26.59; v0 = 1.5; v1 = 1.9; i = linspace(0.1, 1, 9001); k = i.*(kg*(v0 + (v1 - v0)*i) + 2) + 2; m = 280/k(end);
wear = 500*1000*280/(0.1*v1*1e6/4.8); gain = 0; hours = 0;
for t = 1:8760
  g = max(m*(6000*i - P(t)*k)) - wear;
  if g > 0, gain = gain + g; hours = hours + 1; end
end
half = 60*(kg*(v0 + 0.2) + 2 + 2/0.5)/1000 + wear/(m*500);
% C03: hydrogen price at which gas and CO2 cost the same, gas 35 EUR/MWh, CO2 120 EUR/t
even = 10.5/3.6*(35 + 56.1*3.6/1000*120)/60;
% C04: pressure along the pipe with ode45 from 80 bar down to the best pressure found in Python
D = 1.18; q = 4e9/(8760*3600); RT = 8.314462618*288.15; M = 2.016e-3; B = 14.5e-6; A = pi*D^2/4; Re = 4*q/(pi*D*8.75e-6); f = 0.01;
for j = 1:60, f = (-2*log10(0.05e-3/(3.71*D) + 2.51/(Re*sqrt(f))))^-2; end
r = jsondecode(fileread(fullfile(here, 'data', 'results.json'))); names = fieldnames(r.C04.flows); best = r.C04.flows.(names{end});
rho = @(p) M*2*p/RT./(1 + sqrt(1 + 4*B*p/RT));
[~, p] = ode45(@(x, p) -f*(q/A)^2/(2*D*rho(p)), [0 best.km*1000], 80e5, odeset('RelTol', 1e-10, 'AbsTol', 1));
% C05: 1 GW on a falling line of surplus power, summed hour by hour
h = ((1:150000) - 0.5)/100; s = 2000*7.6/1500*(1 - h/1500); twh = sum(min(s, 1))*0.01/1000;
year = 2000*(0.07/(1 - 1.07^-20) + 0.03); cost = year*53.6/(twh*1000);
v = [gain hours half even p(end)/1e5 twh cost]; fprintf('%.9f ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % in MATLAB the numbers are saved and compared by check.py
  id = fopen(fullfile(here, 'data', 'matlab.json'), 'w'); fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.9f', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
