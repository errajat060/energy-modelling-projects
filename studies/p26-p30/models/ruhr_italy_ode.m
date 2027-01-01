function dydt = ruhr_italy_ode(~, y)
  % y(1): storage [MWh], y(2): ramp penalty
  dydt = [0.4 - 0.01*y(1); 0.02*y(1)];
end
