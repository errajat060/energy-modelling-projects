$title Hydrogen plant with perfect knowledge of one week
* The same plant as in model.py, one summer week, checked with a second program.
* All inputs are own assumptions. Prices and solar output: SMARD.de, CC BY 4.0.
$offlisting
set t 'hour' / h1*h168 /;
alias (t, u);
$include week.inc

scalars
  solarkw 'solar power in kW'                  / 800 /
  elkw    'electrolyzer in kW'                 / 500 /
  kwhkg   'electricity in kWh per kg hydrogen' / 52 /
  demand  'hydrogen demand in kg per hour'     / 5 /
  tankkg  'hydrogen tank in kg'                / 120 /
  batkwh  'battery size in kWh'                / 500 /
  batkw   'battery power in kW'                / 250 /
  eff     'battery efficiency each way'        / 0.95 /
  fee     'fees and taxes in EUR per MWh'      / 60 /;

variable cost 'EUR';
positive variables buy(t), sell(t), el(t), charge(t), discharge(t), battery(t), solar(t), tank(t);
equations objective, balance(t), batteryeq(t), tankeq(t);

objective..    cost =e= sum(t, buy(t)*(d(t,'price') + fee) - sell(t)*d(t,'price'))/1000;
balance(t)..   buy(t) + solar(t) + discharge(t) =e= el(t) + charge(t) + sell(t);
batteryeq(t).. battery(t) =e= battery(t-1) + (batkwh/2)$(ord(t) = 1) + eff*charge(t) - discharge(t)/eff;
tankeq(t)..    tank(t) =e= tank(t-1) + (tankkg/2)$(ord(t) = 1) + el(t)/kwhkg - demand;

el.up(t) = elkw;  charge.up(t) = batkw;  discharge.up(t) = batkw;
battery.up(t) = batkwh;  tank.up(t) = tankkg;  solar.up(t) = d(t,'solar')*solarkw;

model plant / all /;
option optcr = 0;
solve plant using lp minimizing cost;
abort$(plant.modelstat <> 1) 'not optimal';
file out / result.txt /;
put out; put cost.l:0:6 /; putclose;
