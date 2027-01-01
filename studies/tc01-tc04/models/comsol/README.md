# COMSOL: inputs for the same bed model

Not run yet. There is no COMSOL licence on the computer that made these results, so this folder holds inputs, not a solved model.

1. New model, 1D, physics **Heat Transfer in Solids** and **Domain ODEs and DAEs**, study **Time Dependent**.
2. Parameters, **Load from file**: `parameters.txt`. Geometry: one interval from 0 to `L_bed`.
3. Variables: `p_abs = p_ref*exp(-dH/(R_const*T)+dS/R_const+hyst)` and `rate = Ca*exp(-Ea/(R_const*T))*max(log(p_in/p_abs),0)*(1-x)`.
4. Domain ODE for the filling `x`: `d(x,t) = rate`, start value 0.
5. Heat: conductivity `k_bed`, density `rho_bed`, heat capacity `cp_s`, heat source `rho_bed*w_max*dH/M_H2*rate`, start value `T_f`. Heat flux `h_w*(T_f-T)` at the left end, insulation at the right end.
6. Solve up to 1000 s. The mean of `x` should reach 0.9 after about 406 s. Python and Octave both give this value.

Save the solved model as `mh_purification_compression.mph` in this folder. `scripts/setup_thermochemical_h2.sh` then runs it in batch mode.
