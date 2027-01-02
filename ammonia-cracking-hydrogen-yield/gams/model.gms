$title Smallest store between a steady plant and a demand that changes with the season (linear program)
$if not set out $set out out.txt
$if not set swing $set swing 0.4
Set d "days" /d001*d365/; Parameter use(d) "use per day over the mean use"; use(d) = 1 + %swing%*cos(2*pi*(ord(d) - 1)/365);
Scalar make "the plant makes the mean"; make = sum(d, use(d))/card(d);
Positive Variables level(d), size; Free Variable z; Equations goal, store(d), limit(d);
goal..     z =e= size;
store(d).. level(d) =e= level(d--1) + make - use(d);
limit(d).. level(d) =l= size;
Model season /all/; Solve season using lp minimizing z; abort$(season.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:10 /; putclose;
