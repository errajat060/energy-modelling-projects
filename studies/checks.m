% The studies soec, carrier and wind once more. Runs in MATLAB and Octave, in the folder studies.
f = fopen('prices_2025.csv'); c = textscan(f, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(f);
p = sort(c{2});

% soec: 4000 hours, 0.25 % more electricity per 1000 h
h = 4000; on = sum(p(1:h)); off = sum(p(h+1:end));
hot = (38*((1 + 0.25/100*40/2)*on + 0.05*off) + 9*30*h) / h / 1000;
pem = 53.2*(1 + 0.2/100*40/2)*on / h / 1000;
fprintf('soec %.4f %.4f\n', hot, pem);

% carrier: 300 km, 75 % waste heat
heat = 65.4/2.016/3.6/0.9*0.25;
fprintf('carrier %.4f %.4f\n', heat + 2*300*3.5/(24*0.062*0.9)/1000, 3 + 2*300*3.5/1000);

% wind: cable 70 %, electrolyzer 10 % of a 1000 MW farm
v = 0.005:0.01:24.995; share = min(1, max(0, (v.^3 - 27)/(10.6^3 - 27)));
hours = 8760*2.26/11.2*(v/11.2).^1.26.*exp(-(v/11.2).^2.26)*0.01;
power = 900*share; over = max(0, power - 700);
used = sum(min(over, 100).*hours);
fprintf('wind %.4f %.4f %.4f %.4f\n', sum(power.*hours)/1000, sum(over.*hours)/1000, used/1000, used/53.2/1000);
