function dydt = ruhr_italy_ode(~, y)
  % This is a function, so it cannot be started alone. Run: [t, y] = ode45(@ruhr_italy_ode, [0 24], [1000; 0]); y(end, :)
  % y(1): storage [MWh], y(2): ramp penalty
  dydt = [0.4 - 0.01*y(1); 0.02*y(1)];
end
