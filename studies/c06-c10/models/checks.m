% Second calculation of C06 to C10. Runs in MATLAB and in GNU Octave, no toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, '..', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); P = c{2};
assert(numel(P) == 8760)
% C06: heat and power plant against a boiler, whole year, two states (off, on)
sw = (35 + 0.20196*80)*((22 + 59)/0.91 - 59/0.92)/22; g = 22*(P - sw); g(g < 0) = 0.5*g(g < 0); off = 0; on = -Inf;
for t = 1:8760, n = max(off - 5000, on) + g(t); off = max(off, on); on = n; end
chp = max(off, on);
% C07: power price at which electrolysis and pyrolysis have the same energy costs, and the hours of 2025 below it
pgas = 16.043/(4*1.008)*50.03/3.6/0.9; equal = pgas*35/(54 - 54/5); hours = sum(P < equal);
% C08: two stacks, a tank for 14 stack hours and a test stand, whole year
cap = 14; z = Inf(cap + 1, 3); z(cap/2 + 1, 1) = 0;
for t = 1:8760
  h = mod(t - 1, 24); d = mod(floor((t - 1)/24) + 2, 7); use = d < 5 && h >= 8 && h < 16; new = Inf(cap + 1, 3);
  for k = 0:2
    best = min(z + 25*repmat(max(k - (0:2), 0), cap + 1, 1), [], 2) + k*1.25*P(t);
    for s = 0:cap
      to = s + k - use; if to >= 0 && to <= cap, new(to + 1, k + 1) = best(s + 1); end
    end
  end
  z = new;
end
loop = min(z(cap/2 + 1, :));
% C09: electrolyzers in MW that replace all hydrogen from gas, and EUR per t of CO2 for that step
h2 = 500*(0.3*25 + 0.5*31.5 + 0.2*38)/1000; mw = h2*1e6*54/5000/1000; avoid = (5.5 - 44.5*0.035)/(44.5*0.20196)*1000;
% C10: tariff of a pipeline with one year of delay, year by year
capex = 1900*(0.7*0.6 + 0.3*3.4) + 3.4*64 + 15*7; cost = 0; kg = 0;
for y = 0:4, cost = cost + capex/5/1.06^(y + 0.5); end
for y = 0:39, w = 1.06^-(6 + y + 0.5); cost = cost + 0.01*capex*w; kg = kg + 2000*min(1, 0.2 + 0.08*y)*w; end
late = cost/kg;
v = [chp equal hours loop mw avoid late]; fprintf('%.9f ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % in MATLAB the numbers are saved and compared by check.py
  id = fopen(fullfile(here, 'data', 'matlab.json'), 'w'); fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.9f', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
