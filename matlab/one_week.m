% Hydrogen plant with perfect knowledge of one summer week, the same case as gams/one_week.gms.
% MATLAB needs the Optimization Toolbox (linprog). Octave uses its built-in glpk instead.
% All inputs are own assumptions. Prices and solar output: SMARD.de, CC BY 4.0.
here = fileparts(mfilename('fullpath'));
raw = fileread(fullfile(here, '..', 'gams', 'week.inc'));
tok = regexp(raw, 'h\d+\s+(-?[\d.]+)\s+([\d.]+)', 'tokens');
d = zeros(numel(tok), 2);
for k = 1:numel(tok), d(k, :) = str2double(tok{k}); end
n = size(d, 1); price = d(:, 1); solar = d(:, 2);

solarkw = 800; elkw = 500; kwhkg = 52; demand = 5; tankkg = 120;
batkwh = 500; batkw = 250; eff = 0.95; fee = 60;

% Order of the variables: buy, sell, electrolyzer, charge, discharge, battery, solar, tank
I = speye(n); Z = sparse(n, n);
D = I - spdiags(ones(n, 1), -1, n, n);          % this hour minus the hour before
Aeq = [ I, -I, -I,       -I,      I,     Z, I, Z;   % power balance
        Z,  Z,  Z,       -eff*I,  I/eff, D, Z, Z;   % battery
        Z,  Z, -I/kwhkg,  Z,      Z,     Z, Z, D];  % tank
beq = [zeros(n, 1); batkwh/2; zeros(n-1, 1); tankkg/2 - demand; -demand*ones(n-1, 1)];
c = [price + fee; -price; zeros(6*n, 1)]/1000;
one = ones(n, 1);
lb = zeros(8*n, 1);
ub = [Inf*one; Inf*one; elkw*one; batkw*one; batkw*one; batkwh*one; solarkw*solar; tankkg*one];

timer = tic;
if exist('OCTAVE_VERSION', 'builtin')
    [x, cost, err, info] = glpk(c, Aeq, beq, lb, ub, repmat('S', 1, 3*n), repmat('C', 1, 8*n), 1);
    assert(err == 0 && info.status == 5, 'not optimal');
else
    [x, cost, flag] = linprog(c, [], [], Aeq, beq, lb, ub);
    assert(flag == 1, 'not optimal');
end
fprintf('COST %.6f SOLVE %.6f\n', cost, toc(timer));
tank = x(7*n+1:8*n);
plot(1:n, tank, 'LineWidth', 1.5); grid on
xlabel('Hour of the week'); ylabel('Hydrogen in the tank, kg'); title('Best plan for one summer week');
