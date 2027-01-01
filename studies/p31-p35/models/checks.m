% Second calculation of P31, P33 and P34 without any solver. Runs in MATLAB and in GNU Octave, no toolbox needed.
% Start it in the folder studies/p31-p35.
id = fopen('../prices_2025.csv'); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); P = c{2};
assert(numel(P) == 8760)
% P31: with a full booking the plant simply takes the cheapest hours
s = sort(P); cost = 100*sum(s(1:4000)) + 26.11*1000*39.41/53.6*100; limit = sum(s(4000) - s(1:4000))/(1000*39.41/53.6);
% P33: pressure along the pipe with ode45, the flow is found by bisection
D = 0.98; L = 100e3; RT = 8.314462618*283.15; M = 2.016e-3; B = 14.3e-6; mu = 8.6e-6; A = pi*D^2/4; flow = zeros(1,3); k = [0.01 0.05 0.1]*1e-3;
rho = @(p) M*2*p/RT./(1 + sqrt(1 + 4*B*p/RT)); o = odeset('RelTol', 1e-9, 'AbsTol', 1);
for j = 1:3
  a = 50; b = 200;
  for it = 1:40
    m = (a + b)/2; Re = 4*m/(pi*D*mu); f = 0.01;
    for q = 1:60, f = (-2*log10(k(j)/(3.71*D) + 2.51/(Re*sqrt(f))))^-2; end
    [~, p] = ode45(@(x, p) -f*(m/A)^2/(2*D*rho(max(p, 1e5))), [0 L], 80e5, o);
    if p(end) > 60e5, a = m; else, b = m; end
  end
  flow(j) = m;
end
% P34: two states (off, on), hour by hour (dynamic programming), the whole year
g = 4000/53.6 - P - 6.25; off = 0; on = -Inf;
for t = 1:8760
  n = max(off - 5*6.25, on) + g(t); off = max(off, on); on = n;
end
fprintf('%.6f %.6f %.6f %.6f %.6f %.6f\n', cost, limit, flow, 100*max(off, on));
