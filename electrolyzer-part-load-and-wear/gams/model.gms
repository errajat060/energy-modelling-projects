$title Load of an electrolyzer with the lowest cost of power and stack (nonlinear program)
$if not set out $set out out.txt
$if not set stack $set stack 500
Scalar price "EUR per MWh" /60/, full "MWh per t at full load", life "running hours of a stack";
full = 26.59*1.9 + 2 + 2; life = 0.1*1.9e6/4.8;
Variables z, load, kwh; Equations goal, energy;
goal..   z =e= price*kwh/1000 + %stack%*full/life/load;
energy.. kwh =e= 26.59*(1.5 + 0.4*load) + 2 + 2/load;
load.lo = 0.1; load.up = 1; load.l = 0.5;
Model best /all/; Solve best using nlp minimizing z; abort$(best.modelStat > 2) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:10 / load.l:0:8 /; putclose;
