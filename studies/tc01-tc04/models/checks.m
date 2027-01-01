% Second calculation of TC-01 to TC-04 in MATLAB or GNU Octave, no toolbox needed. Prints one number per line.
% It is written separately from models.py: nodes sit on the cell edges, not in the cell centres, and the time steps are written out here.
1;
function v = pdes(c), v = exp(-30800./(8.314462*(c + 273.15)) + 108/8.314462); end
function dy = layer(y, mode, p, fluid, L, k, h, f, n)
  R = 8.314462; rho = 3582; w = 95/7164; cp = 419; dz = L/(n - 1);
  c = y(1:n); x = y(n+1:2*n); T = c + 273.15; pd = pdes(c);
  if mode > 0
    r = f*59.187*exp(-21179.6./(R*T)).*max(log(p./(pd*exp(0.2))), 0).*(1 - x);
  else
    r = 9.57*exp(-16473./(R*T)).*min((p - pd)./pd, 0).*x;
  end
  flux = [h*(fluid - c(1)); k*(c(1:n-1) - c(2:n))/dz; 0]; v = [dz/2; dz*ones(n-2, 1); dz/2];
  dy = [(-diff(flux)./v + rho*w*30800/2.01588e-3*r)/(rho*cp); r];
end
function val = reached(y, target, n)
  x = y(n+1:2*n); val = (sum(x) - (x(1) + x(n))/2)/(n - 1) - target;
end
function t = bedtime(mode, p, fluid, L, k, h, f)
  % linearly implicit steps of second order (Rosenbrock, ROS2) with step size control, stops when the mean filling reaches the goal
  n = 41; if mode > 0, x0 = 0; goal = 0.9; else, x0 = 1; goal = 0.1; end
  y = [fluid*ones(n, 1); x0*ones(n, 1)]; F = @(y) layer(y, mode, p, fluid, L, k, h, f, n); mean1 = @(y) reached(y, goal, n);
  t = 0; dt = 1e-4; g = 1 + 1/sqrt(2); I = eye(2*n); scale = [10*ones(n, 1); ones(n, 1)]; old = mean1(y); tol = 2e-5;
  while t < 4e5
    f0 = F(y); J = zeros(2*n); d = 1e-6*scale;
    for c = 1:3                                         % neighbouring nodes only, so three groups of columns are enough
      for b = 0:1
        q = c:3:n; e = zeros(2*n, 1); e(q + b*n) = d(q + b*n); df = F(y + e) - f0;
        for i = q, near = max(1, i - 1):min(n, i + 1); rows = [near, i + n]; J(rows, i + b*n) = df(rows)/d(i + b*n); end
      end
    end
    while true
      A = I - g*dt*J; k1 = A\f0; k2 = A\(F(y + dt*k1) - 2*k1); new = y + dt*(1.5*k1 + 0.5*k2);
      err = max(abs(dt*(k1 + k2)/2)./scale); if err <= tol*50, break; end
      dt = dt*max(0.2, 0.8*sqrt(tol*50/err));
    end
    now = mean1(new);
    if old*now <= 0, t = t + dt*old/(old - now); return; end
    t = t + dt; y = new; old = now; dt = dt*min(2, 0.8*sqrt(tol*50/max(err, 1e-12)));
  end
  error('goal not reached');
end
fprintf('%.10g\n', bedtime(1, 10, 20, 0.01, 2.4, 1000, 1), bedtime(-1, 1, 20, 0.01, 2.4, 1000, 1), bedtime(1, 10, 20, 0.02, 19, 1000, 1), ...
  bedtime(-1, 1, 20, 0.01, 2.4, 20, 1), bedtime(1, 16, 20, 0.01, 2.4, 1000, 0.1));
% TC-01: share of hydrogen that stays, H2/N2 50/50 at 20 bar, from a mole balance
pa = pdes(20)*exp(0.2); inert = 0.5; gone = inert*pa/(20 - pa); fprintf('%.10g\n', 1 - gone/0.5);
% TC-04: TiFe, room 15 C, outside 35 C
R = 8.314462; lp = @(c) -28100/(R*(c + 273.15)) + 106/R; rat = exp(lp(40) + 0.2 - lp(10)); g = 1.405;
work = integral(@(s) (1 + s).^((g - 1)/g - 1), 0, rat - 1)*R*283.15/0.55;   % adiabatic work as an integral of v dp
fprintf('%.10g\n', (28100 - 419*30/0.012*2.01588e-3)/work);
