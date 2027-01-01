% Solve P26-P30 dispatch LPs in MATLAB (needs Optimization Toolbox) and run the storage ODE check.
root = fullfile(fileparts(mfilename('fullpath')), '..', '..');
inp = jsondecode(fileread(fullfile(root, 'data', 'p26_p30_inputs.json')));
ids = fieldnames(inp);
T = 24;
hasOpt = license('test', 'Optimization_Toolbox');
fprintf('Optimization_Toolbox available: %d\n', hasOpt);
for i = 1:numel(ids)
    c = inp.(ids{i});
    price = c.price(:); off = c.offtake(:); k = 1000 / c.kwh;
    if hasOpt
        A = zeros(T, 2*T); b = -off; b(1) = b(1) + c.s0;
        for t = 1:T
            A(t, T+t) = 1; A(t, t) = -k;
            if t > 1, A(t, T+t-1) = -1; end
        end
        lb = [zeros(T,1); zeros(T-1,1); c.s0];
        ub = [c.cap*ones(T,1); c.smax*ones(T,1)];
        [~, fval] = linprog([price; zeros(T,1)], [], [], A, b, lb, ub, optimoptions('linprog','Display','off'));
        fprintf('%s %s MATLAB linprog cost %.2f\n', ids{i}, c.name, fval);
    end
end
[~, y] = ode45(@ruhr_italy_ode, [0 24], [1000; 0]);
fprintf('ODE check: end storage %.1f MWh, ramp penalty %.1f\n', y(end,1), y(end,2));
disp('MATLAB_OK');
