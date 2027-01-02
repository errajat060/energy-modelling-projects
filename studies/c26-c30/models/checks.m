% Second calculation of C26 to C30 in MATLAB, no toolbox needed.
here = fileparts(fileparts(mfilename('fullpath')));
id = fopen(fullfile(here, '..', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); price = c{2};
sky = readtable(fullfile(here, 'data', 'weather_2025_cottbus.csv'));
assert(numel(price) == 8760 && height(sky) == 8760)
r = struct();
v = sky.wind_ms*1.2^0.14;   % wind at 120 m
air = 0.88*min((v.^3 - 27)/(11^3 - 27), 1);  air(v < 3 | v > 25) = 0;
sun = max(0.86*sky.sun_wm2/1000.*(1 - 0.004*(sky.temp_c + 0.03*sky.sun_wm2 - 25)), 0);

% C26: energy from the backup plant, if the battery takes every surplus. The second year counts.
supply = 100*(0.5*air/mean(air) + 0.5*sun/mean(sun));
r.c26_mwh = backup(supply);
r.c26_mwh_double = backup(2*supply);

% C27: without a store, every hour takes the cheaper of power and gas
day = mean(reshape(sky.temp_c, 24, []), 1);
cold = max(15 - day, 0);
heat = repelem(20 + 170*cold/max(cold), 24)';
gasHeat = (35 + 56.1*3.6/1000*80)/0.92;
r.c27_no_store = cheapest(price, heat, gasHeat);
r.c27_no_store_fee = cheapest(price + 30, heat, gasHeat);

% C28: years of waiting after which the own plant is cheaper, found as the zero of the cost difference
build = 54/8760*2000;                              % EUR per kg and year
run = 54*mean(price)/1000 + 0.03*build;
worth = @(a, b) integral(@(t) 1.07.^(-t), a, b);   % EUR today for 1 EUR per year
extra = @(trailer, t) build + (run - trailer)*worth(0, t) + (min(run, 5) - 5)*worth(t, 20);
r.c28_wait_9 = fzero(@(t) extra(9, t), [0.01 19.9]);
r.c28_wait_7 = fzero(@(t) extra(7, t), [0.01 19.9]);

% C29: power that cannot leave the park
park = 1000*air + 1500*sun;
r.c29_no_battery = sum(max(2*park - 1000, 0))/sum(2*park);
[r.c29_battery, r.c29_ely_hours] = behind(2*park);

% C30: the fund year by year, with the payments written as sums over the years
pay = @(back) sum(1000/30*(1 + back).^-(13:42))/sum((1 + back).^-(0:12));
[r.c30_year_low, r.c30_open_low] = fund(pay(0.02), 0, 0);
[r.c30_year_taken, r.c30_open_taken] = fund(pay(0.01), 0.01, 100);

v = [r.c26_mwh r.c26_mwh_double r.c27_no_store r.c27_no_store_fee r.c28_wait_9 r.c28_wait_7 r.c29_no_battery r.c29_battery r.c29_ely_hours r.c30_year_low r.c30_open_low r.c30_year_taken r.c30_open_taken]; fprintf('%.9f ', v); fprintf('\n');
id = fopen(fullfile(here, 'data', 'matlab.json'), 'w'); fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.9f', x), v, 'UniformOutput', false), ', ')); fclose(id);

function total = backup(supply)
level = 200;
for year = 1:2
    total = 0;
    for s = supply'
        if s > 100
            level = min(400, level + 0.9*min(s - 100, 100));
        else
            out = min([100 - s, 100, level]);
            level = level - out;
            total = total + 100 - s - out;
        end
    end
end
end

function eur = cheapest(price, heat, gasHeat)
power = min(120, heat/0.99).*(price/0.99 < gasHeat);
eur = sum(price.*power + gasHeat*(heat - 0.99*power));
end

function [share, hours] = behind(supply)
level = 0;  over = 0;  used = 0;
for s = supply'
    if s > 1000
        into = min([s - 1000, 400, (1600 - level)/0.9]);
        level = level + 0.9*into;
        over = over + s - 1000 - into;
        used = used + min(s - 1000 - into, 100);
    else
        level = level - min([1000 - s, 400, level]);
    end
end
share = over/sum(supply);
hours = used/100;
end

function [first, openWork] = fund(pay, back, taken)
money = 0;  first = 0;  openWork = 0;
for y = 2026:2068
    money = money*(1 + back) + pay*(y <= 2038) - taken*(y == 2032);
    if y > 2038
        paid = min(money, 1000/30);
        money = money - paid;
        if 1000/30 - paid > 1e-6
            openWork = openWork + 1000/30 - paid;
            if first == 0, first = y; end
        end
    end
end
end
