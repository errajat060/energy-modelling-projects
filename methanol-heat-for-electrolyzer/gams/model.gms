$title Cheapest hydrogen for 1 t of methanol, normal or hot electrolyzer (linear program)
$if not set out $set out out.txt
$if not set power $set power 80
Scalar hydrogen "t per t of methanol", heat "MWh of steam per t of hydrogen", steam "EUR per MWh"; hydrogen = 3*2.016/32.042; heat = 18.015/2.016*(2745.9 - 84)/3600; steam = (35 + 0.0561*3.6*80)/0.92;
Positive Variables normal, hot, reactor, bought; Free Variable z; Equations goal, need, warm;
goal.. z =e= %power%*(54*normal + 40*hot) + steam*bought;
need.. normal + hot =e= hydrogen;
warm.. reactor + bought =g= heat*hot;
reactor.up = 49.5/32.042/3.6;
Model methanol /all/; Solve methanol using lp minimizing z; abort$(methanol.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:10 /; putclose;
