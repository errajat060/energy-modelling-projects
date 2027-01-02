function t = bedtime(fill, L, k, h)
% Seconds until 90 % of a layer with the thickness L is filled (fill = 1) or emptied (fill = 0). Water or air at 20 C, 10 or 1 bar.
% Linearly implicit steps of second order (Rosenbrock, ROS2) with control of the step size.
n = 41;
if fill, p = 10; x0 = 0; goal = 0.9; else, p = 1; x0 = 1; goal = 0.1; end
y = [20*ones(n, 1); x0*ones(n, 1)]; F = @(y) layer(y, fill, p, L, k, h, n);
t = 0; dt = 1e-4; g = 1 + 1/sqrt(2); I = eye(2*n); scale = [10*ones(n, 1); ones(n, 1)]; old = filled(y, n) - goal; tol = 1e-3;
while t < 4e5
  f0 = F(y); J = zeros(2*n); d = 1e-6*scale;
  for c = 1:3                                           % only neighbours count, so three groups of columns are enough
    for b = 0:1
      q = c:3:n; e = zeros(2*n, 1); e(q + b*n) = d(q + b*n); df = F(y + e) - f0;
      for i = q, rows = [max(1, i - 1):min(n, i + 1), i + n]; J(rows, i + b*n) = df(rows)/d(i + b*n); end
    end
  end
  while true
    A = I - g*dt*J; k1 = A\f0; k2 = A\(F(y + dt*k1) - 2*k1); new = y + dt*(1.5*k1 + 0.5*k2);
    err = max(abs(dt*(k1 + k2)/2)./scale); if err <= tol, break; end
    dt = dt*max(0.2, 0.8*sqrt(tol/err));
  end
  now = filled(new, n) - goal;
  if old*now <= 0, t = t + dt*old/(old - now); return; end
  t = t + dt; y = new; old = now; dt = dt*min(2, 0.8*sqrt(tol/max(err, 1e-12)));
end
error('goal not reached');
end

function dy = layer(y, fill, p, L, k, h, n)
R = 8.314462; rho = 3582; w = 95/7164; cp = 419; dz = L/(n - 1);
c = y(1:n); x = y(n+1:2*n); T = c + 273.15; pd = exp(-30800./(R*T) + 108/R);
if fill
  r = 59.187*exp(-21179.6./(R*T)).*max(log(p./(pd*exp(0.2))), 0).*(1 - x);
else
  r = 9.57*exp(-16473./(R*T)).*min((p - pd)./pd, 0).*x;
end
flux = [h*(20 - c(1)); k*(c(1:n-1) - c(2:n))/dz; 0]; size1 = [dz/2; dz*ones(n-2, 1); dz/2];
dy = [(-diff(flux)./size1 + rho*w*30800/2.01588e-3*r)/(rho*cp); r];
end

function m = filled(y, n)
x = y(n+1:2*n); m = (sum(x) - (x(1) + x(n))/2)/(n - 1);
end
