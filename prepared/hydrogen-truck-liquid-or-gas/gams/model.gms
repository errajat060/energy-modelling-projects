$title Liquid or compressed hydrogen: the distance at which both ways cost the same, as two equations (linear program)
* data.gms is written by check.py and holds the mean price of power in 2025. Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0.
$if not set out $set out out.txt
$if not set truck $set truck 1000
$if not set day $set day 10000
$include data.gms
Set s "stages of the compressor" /1*3/;
Scalar ratio, yearly, gasKwh, plant;
ratio = (500/30)**(1/3); yearly = 0.07/(1 - 1.07**(-20)) + 0.03;
gasKwh = sum(s, 1.41/0.41*4.1242*303.15*(ratio**(0.41/1.41) - 1) + 5.7e-4*4.1242*303.15*30*(ratio**ord(s) - ratio**(ord(s) - 1)))/0.75/0.95/3600;
plant = 50e6*(%day%/6000)**(log(16)/log(200/6))*yearly/(%day%*365);
Free Variables km, eur; Equations liquid, gas;
liquid.. eur =e= 11*meanPrice/1000 + plant + 2*2.5*km/3500;
gas..    eur =e= gasKwh*meanPrice/1000 + 0.35 + 2*2.5*km/%truck%;
Model road /all/; Solve road using lp minimizing eur; abort$(road.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put km.l:0:8 /; putclose;
