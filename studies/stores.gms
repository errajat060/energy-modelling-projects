$title Hydrogen store between an electrolyzer and a consumer
$onText
The same model twice: a salt cavern with a flat need, and a tank in front of a methanol reactor.
Two weeks in January 2025, because the free GAMS licence limits the size of a model.
Prices: Bundesnetzagentur | SMARD.de, CC BY 4.0. The inputs are explained in models.py.
Run: gams stores.gms   Another solver: gams stores.gms lp=highs
$offText
Set t 'hours' / t1*t336 /, k 'case' / cavern, methanol /;
Parameter price(t) 'EUR per MWh' /
  t1 108.28, t2 107.72, t3 108.41, t4 108.04, t5 108.75, t6 114.92, t7 134.49, t8 191.79,
  t9 307.24, t10 315.02, t11 311.03, t12 304.8, t13 311.02, t14 309.34, t15 285.83, t16 301.74,
  t17 333.52, t18 377.99, t19 324.74, t20 270.09, t21 181.66, t22 150.87, t23 141.16, t24 123.9,
  t25 126.33, t26 119.12, t27 117.62, t28 115.03, t29 115.75, t30 123.27, t31 138.7, t32 173.04,
  t33 199.65, t34 175.0, t35 151.9, t36 140.64, t37 131.13, t38 130.58, t39 138.42, t40 163.04,
  t41 179.2, t42 191.56, t43 184.32, t44 179.97, t45 159.6, t46 141.6, t47 135.29, t48 123.75,
  t49 118.87, t50 118.39, t51 115.71, t52 114.72, t53 115.48, t54 122.16, t55 140.8, t56 175.01,
  t57 208.13, t58 175.34, t59 158.0, t60 140.73, t61 126.44, t62 124.03, t63 132.99, t64 151.98,
  t65 170.21, t66 178.79, t67 179.92, t68 174.22, t69 157.91, t70 145.0, t71 139.97, t72 126.84,
  t73 125.29, t74 121.05, t75 120.98, t76 118.85, t77 116.46, t78 119.77, t79 119.75, t80 133.39,
  t81 145.63, t82 144.1, t83 131.21, t84 121.56, t85 118.87, t86 115.01, t87 119.32, t88 133.32,
  t89 149.71, t90 164.59, t91 167.57, t92 167.85, t93 156.12, t94 143.42, t95 136.4, t96 129.36,
  t97 129.73, t98 124.2, t99 123.05, t100 121.24, t101 120.18, t102 120.0, t103 121.57, t104 123.33,
  t105 123.6, t106 125.16, t107 125.19, t108 121.56, t109 112.25, t110 107.51, t111 116.81, t112 126.29,
  t113 140.15, t114 149.67, t115 159.04, t116 156.6, t117 149.06, t118 139.26, t119 130.99, t120 122.94,
  t121 122.27, t122 119.44, t123 116.56, t124 114.41, t125 115.45, t126 127.54, t127 161.71, t128 276.48,
  t129 431.99, t130 291.7, t131 236.29, t132 187.48, t133 176.0, t134 171.39, t135 191.85, t136 277.17,
  t137 402.12, t138 583.4, t139 473.28, t140 295.57, t141 220.0, t142 170.0, t143 152.51, t144 137.98,
  t145 127.52, t146 121.65, t147 116.67, t148 113.86, t149 113.54, t150 122.34, t151 142.2, t152 190.06,
  t153 248.32, t154 211.68, t155 198.05, t156 161.5, t157 147.44, t158 142.83, t159 150.05, t160 173.43,
  t161 212.13, t162 301.15, t163 251.93, t164 202.68, t165 174.84, t166 155.19, t167 138.6, t168 125.29,
  t169 128.0, t170 125.06, t171 122.22, t172 121.66, t173 123.16, t174 128.32, t175 156.92, t176 208.25,
  t177 238.6, t178 199.41, t179 179.06, t180 172.94, t181 165.0, t182 170.0, t183 179.92, t184 195.67,
  t185 199.04, t186 208.99, t187 180.43, t188 167.08, t189 134.49, t190 127.78, t191 128.09, t192 114.68,
  t193 113.7, t194 108.88, t195 105.58, t196 100.01, t197 97.59, t198 100.01, t199 106.41, t200 136.6,
  t201 159.03, t202 155.42, t203 130.94, t204 116.1, t205 94.93, t206 88.56, t207 85.86, t208 89.8,
  t209 89.87, t210 106.75, t211 112.0, t212 101.87, t213 86.36, t214 74.28, t215 75.68, t216 58.23,
  t217 69.03, t218 58.16, t219 45.05, t220 40.6, t221 50.17, t222 73.2, t223 85.44, t224 109.16,
  t225 116.23, t226 96.34, t227 88.9, t228 78.44, t229 76.48, t230 74.69, t231 74.51, t232 74.51,
  t233 75.25, t234 83.02, t235 88.59, t236 91.78, t237 84.99, t238 80.79, t239 91.97, t240 86.29,
  t241 59.04, t242 64.96, t243 63.55, t244 67.17, t245 76.77, t246 76.89, t247 79.32, t248 76.89,
  t249 88.99, t250 87.31, t251 86.32, t252 88.15, t253 82.55, t254 81.98, t255 89.0, t256 111.07,
  t257 132.97, t258 145.85, t259 151.0, t260 147.53, t261 137.6, t262 134.61, t263 132.26, t264 122.03,
  t265 126.21, t266 115.79, t267 111.3, t268 106.85, t269 105.43, t270 107.86, t271 110.6, t272 117.62,
  t273 124.17, t274 121.97, t275 105.51, t276 102.57, t277 96.73, t278 90.02, t279 92.52, t280 111.63,
  t281 125.92, t282 132.77, t283 118.94, t284 90.32, t285 78.93, t286 68.26, t287 49.25, t288 23.89,
  t289 40.14, t290 35.26, t291 26.38, t292 14.07, t293 10.1, t294 21.52, t295 34.1, t296 56.99,
  t297 71.76, t298 62.96, t299 45.57, t300 40.11, t301 35.66, t302 38.37, t303 53.95, t304 86.79,
  t305 102.46, t306 118.56, t307 118.67, t308 100.05, t309 94.07, t310 85.08, t311 82.26, t312 69.28,
  t313 76.92, t314 71.53, t315 57.33, t316 69.28, t317 76.92, t318 77.59, t319 98.22, t320 125.45,
  t321 147.5, t322 135.3, t323 120.53, t324 116.34, t325 114.75, t326 117.39, t327 121.33, t328 139.91,
  t329 147.0, t330 149.6, t331 134.94, t332 128.9, t333 94.76, t334 87.26, t335 79.8, t336 64.43
/;
Table d(k,*) 'data of the two cases'
            low   high   plant  store  swing  extra
  cavern    1     1      2      72     0.25   1
  methanol  0.5   1.2    2      12     2      0.5 ;
Scalar need 'MWh per t of hydrogen' / 53.2 /;
Parameter now(*) 'data of the running case', result(k);
now('low') = 0; now('high') = 0; now('plant') = 0; now('store') = 0; now('swing') = 0; now('extra') = 0;
Positive Variables made(t), in(t), out(t), used(t), level(t);
Variable cost;
Equations balance(t), store(t), total, objective;
balance(t)..  made(t) + out(t) =e= used(t) + in(t);
store(t)..    level(t) =e= level(t--1) + in(t) - out(t);
total..       sum(t, used(t)) =e= card(t);
objective..   cost =e= sum(t, need*price(t)*made(t) + now('extra')*max(price(t),0)*in(t) + 0.001*out(t));
Model plan / all /;
option limRow = 0, limCol = 0;
loop(k,
  now('low') = d(k,'low'); now('high') = d(k,'high'); now('plant') = d(k,'plant');
  now('store') = d(k,'store'); now('swing') = d(k,'swing'); now('extra') = d(k,'extra');
  made.up(t) = now('plant'); in.up(t) = now('swing'); out.up(t) = now('swing');
  used.lo(t) = now('low'); used.up(t) = now('high'); level.up(t) = now('store');
  solve plan using lp minimizing cost;
  abort$(plan.modelStat <> 1 and plan.modelStat <> 2) 'not solved';
  result(k) = cost.l/card(t);
);
* EUR per kg of hydrogen, and EUR per t of methanol
result('cavern') = result('cavern')/1000;
result('methanol') = result('methanol')*3*2.016/32.042;
file f / 'stores_result.txt' /; put f; loop(k, put k.tl:0, ' ', result(k):0:6 /); putclose f;
display result;
