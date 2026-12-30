# Lesson: Plan, do one hour, plan again

By Rajat Kumar. For readers who know a little Python. About 20 minutes.

Open a terminal in this folder, start `python` and type the blocks one after the other. The outputs come from running exactly this code.

**What you will be able to do:** write a plan as a linear program, move it through time, and see why the end of a plan needs care.

## 1. Two prices, by hand

A plant must deliver 5 kg of hydrogen every hour and needs 52 kWh per kg, so 260 kWh per hour. Fees are 60 EUR/MWh. Without tank, battery and sun it pays for two hours at 50 and 100 EUR/MWh:

0.26 MWh x (50 + 60) + 0.26 MWh x (100 + 60) = 70.20 EUR

```python
import numpy as np
from model import *

price = np.array([50.0, 100.0]); dark = np.zeros(2)
bare = Plant(solar_kw=0, battery_kwh=0, battery_kw=0, tank_kg=0, start_share=0)
print(round(money(bare, price, perfect(bare, price, dark)).sum(), 2), 'EUR')
```

Output:

```text
70.2 EUR
```

## 2. Add a tank

The electrolyzer can take 500 kW, so in the cheap hour it can make 500 / 52 = 9.6 kg and store 4.6 kg for the expensive hour.

```python
tank = Plant(solar_kw=0, battery_kwh=0, battery_kw=0, tank_kg=10, start_share=0)
r = perfect(tank, price, dark)
print(r['electrolyzer'].round(), 'kW')
print(round(money(tank, price, r).sum(), 2), 'EUR')
```

Output:

```text
[500.  20.] kW
58.2 EUR
```

## 3. Look only one hour ahead

Now the plant plans one hour, does it, and plans again.

```python
r = rolling(tank, price, dark, horizon=1)
print(r['electrolyzer'].round(), 'kW')
print(round(money(tank, price, r).sum(), 2), 'EUR')
```

Output:

```text
[260. 260.] kW
70.2 EUR
```

The tank is there, but the plan does not know that power will be expensive. Filling the tank looks like a waste.

## 4. Give leftover hydrogen a value

Hydrogen in the tank is worth something, because it saves buying power later. One kilogram costs 52 kWh x 0.11 EUR = 5.72 EUR in the cheap hour and 8.32 EUR in the expensive one. A value of 6 EUR/kg lies between them.

```python
r = rolling(tank, price, dark, horizon=1, value_eur_kg=6)
print(r['electrolyzer'].round(), 'kW')
print(round(money(tank, price, r).sum(), 2), 'EUR')
```

Output:

```text
[500.  20.] kW
58.2 EUR
```

The plant still sees only one hour, but it now decides as well as the plan with full knowledge.

## 5. A real week

```python
price, solar = read_data()
price, solar = price[3840:4008], solar[3840:4008]
for h in (1, 6, 24, 168):
    print(h, 'hours:', round(money(Plant(), price, rolling(Plant(), price, solar, h)).sum()), 'EUR')
```

Output:

```text
1 hours: 2798 EUR
6 hours: 1031 EUR
24 hours: 98 EUR
168 hours: 77 EUR
```

## Exercise

Try the values 5 and 9 EUR/kg in section 4. Which one leaves the tank empty, and what happens at the other one in the last hour? Explain it with the two costs per kilogram before you run it.

## Continue

The full year is in the [paper](paper/paper.pdf). Text and code: [MIT licence](LICENSE).
