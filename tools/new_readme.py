import json, shutil, sys
from pathlib import Path
from urllib.parse import quote
N=Path('/home/user/new'); OLD=Path('/home/user/solar-hydrogen-microgrid-sizing'); GH='https://github.com/errajat060/'; WEB='https://errajat060.github.io/energy-modelling-projects/'
SM=('Power prices: Bundesnetzagentur, SMARD.de','https://www.smard.de/en'); OM=('Weather data: ERA5, Open-Meteo.com','https://open-meteo.com/en/docs/historical-weather-api')
TITLE={'solar-hydrogen-microgrid-sizing':'How big must a solar and hydrogen island grid be?','electrolyzer-waste-heat-district-energy':'Can the waste heat of an electrolyzer warm homes?','offshore-wind-hydrogen-water':'Can an offshore wind plant make hydrogen and its own water?',
'electrolyzer-day-ahead-market-2025':'What does a flexible electrolyzer save on the power market?','hydrogen-pipeline-vs-onsite-germany':'Hydrogen by pipeline or made on site?','pem-electrolyzer-model':'How does a PEM electrolyzer behave, from the cell to the plant?',
'compressed-hydrogen-bunkering':'Why does a hydrogen vessel get hot when it is filled?','italy-h2-valley-rail-refueling-opt':'Hydrogen for trains and buses in an Italian valley','co2-price-investment-gams':'Which power plants are built when CO2 gets a price?','alkaline-electrolysis-plant-balance':'How much power does an alkaline plant need at part load?'}
R={}
def res(n): return json.loads((N/n/'results/results.json').read_text())
b=res('electrolyzer-blocks-wind-following'); w=res('electrolyzer-grid-reserve-cost'); g=res('green-hydrogen-hourly-matching'); c=res('hydrogen-cavern-storage-value'); h=res('town-heat-from-cheap-power'); p=res('hydrogen-pipeline-repurposing')
M=lambda x:f'{x/1e6:.0f}'
R['electrolyzer-blocks-wind-following']=dict(id='C36',page='company-questions-8/',t='One large electrolyzer or many small blocks on wind power?',
 q='An electrolyzer cannot run at very low power. If it follows the wind, one large block must stop often. Do many small blocks help, and by how much? The model follows the wind near Papenburg through all 8,760 hours of 2025.',
 a=f"Yes. A plant with 320 MW stands still in **{b['blocks']['1']['stopped']:,} hours per year as one block and in {b['blocks']['8']['stopped']:,} hours as eight blocks**. It makes {b['blocks']['8']['t']:,.0f} t of hydrogen instead of {b['blocks']['1']['t']:,.0f} t.",
 rows=[('Blocks','Hours without hydrogen','Hydrogen per year','Stops per year','Lost if one block is broken')]+[(n,f"{v['stopped']:,}",f"{v['t']:,.0f} t",f"{v['stops']}",f"{b['broken'][n]:.0%}") for n,v in b['blocks'].items()],
 more='From eight to sixteen blocks, the gain is small. A lower lowest load helps one large block most.',
 how=['The wind speed is raised to the height of the hub and turned into power with a simple power curve.','In every hour, as many blocks run as the wind can keep above their lowest load.','GAMS solves the same question for two weeks as a mixed-integer program: the number of running blocks is a whole number.'],
 lim=['The plant gets power only from wind farms with 500 MW near the coast.','Every block needs at least 25 % of its full load. Results for 10 % and 40 % are in the chart.','The wind comes from one place, so it is less steady than many wind farms together.','The time to start, the wear from stops and the price of smaller blocks are left out.'],
 src=[OM,('320 MW in Emden: Siemens Energy','https://www.siemens-energy.com/global/en/home/press-releases/siemens-energy-wins-contract-for-large-scale-hydrogen-project-fr.html')],own='python model.py --blocks 4 --lowest 0.2',
 data='`wind_2025.csv`: wind speed in m/s at 100 m near Papenburg, every hour of 2025 in UTC, ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0',
 rel=['electrolyzer-grid-reserve-cost','green-hydrogen-hourly-matching','offshore-wind-hydrogen-water','pem-electrolyzer-model'],skill='mixed-integer programming in GAMS, a fast rule in Python that gives the same optimum, tests by trying all cases',py=('NumPy',))
v=w['hydrogen']['5.0']
R['electrolyzer-grid-reserve-cost']=dict(id='C37',page='company-questions-8/',t='What does a reserve for the grid cost an electrolyzer?',
 q='The grid needs plants that can quickly use less or more power. An electrolyzer can do both, but it must wait for the call: it has to run, or it has to stand still. How much money does it lose by waiting? The model uses the German power prices of all 8,760 hours of 2025.',
 a=f"Very little, if the plant may choose the promise in every block of four hours: **{v['best']:.2f} EUR per MW and hour**, and nothing at all in {v['free']:.0%} of the blocks. If it always had to promise the same, it would lose {v['less']:.0f} EUR for less or {v['more']:.0f} EUR for more.",
 rows=[('Price of hydrogen','Free choice','Always less','Always more','Blocks without a loss')]+[(f'{float(k):.0f} EUR/kg',f"{x['best']:.2f}",f"{x['less']:.2f}",f"{x['more']:.2f}",f"{x['free']:.0%}") for k,x in w['hydrogen'].items()],
 more='The four middle columns are in EUR per MW and hour.'.replace('four middle','three middle'),
 how=['Hydrogen is worth a fixed price. Below a certain power price, running pays.','To promise "I can use less", the plant must run. To promise "I can use more", it must stand still. The model adds up what each promise costs.','GAMS solves two weeks as a linear program, in which the plant chooses the promise itself.'],
 lim=['This is the lowest price for the plant, not what the market pays.','All prices are known in advance, and power costs the market price without fees.','Starts, wear, the lowest load and the energy that is really called are left out.'],
 src=[SM,('Reserve for the grid: Amprion','https://www.amprion.net/Energy-Market/Market-Platform/Control-Energy/'),('100 MW in the Rheinland: European Commission, CORDIS','https://cordis.europa.eu/article/id/463255-two-power-deals-for-renewable-hydrogen-electrolyser')],own='python model.py --hydrogen 4.5',
 data='`prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0',
 rel=['electrolyzer-blocks-wind-following','town-heat-from-cheap-power','electrolyzer-day-ahead-market-2025','pem-electrolyzer-model'],skill='opportunity cost on the power market, linear programming in GAMS, a second calculation hour by hour',py=('NumPy',))
R['green-hydrogen-hourly-matching']=dict(id='C38',page='company-questions-8/',t='How much wind does green hydrogen need, matched by the month or by the hour?',
 q='In the EU, power for green hydrogen must match wind or sun in every month, and from 2030 in every hour. How much more wind does the hourly rule take? The model uses the wind over the North Sea in all 8,760 hours of 2025.',
 a=f"For 11,000 t per year from a plant with 100 MW, the contract grows from **{g['month']:.0f} MW to {g['hour']:.0f} MW of offshore wind**. With the smaller contract, only {g['same']:,.0f} t would count by the hour.",
 rows=[('Green hydrogen per year','Match per month','Match per hour')]+[(f'{int(k):,} t',f"{x['month']:.0f} MW",f"{x['hour']:.0f} MW") for k,x in g['tonnes'].items()],
 more='Up to about 7,000 t, both rules need the same wind. After that, the calm hours make every further tonne expensive.',
 how=['The wind speed is turned into power with a simple power curve.','For each rule, the model counts the power that can be used and finds the smallest contract by halving the interval.','GAMS compares both rules for two weeks: the cheapest way to use 15,000 MWh.'],
 lim=['Wind from one place in one year, through a simple model of a turbine.','Solar power, a battery or wind farms in other places would lower the need.','The other EU rules, for example for new wind farms, are left out, and the rule can still change.'],
 src=[OM,SM,('Rules for green hydrogen: Regulation (EU) 2023/1184','https://eur-lex.europa.eu/eli/reg_del/2023/1184/oj/eng'),('100 MW in Lingen: bp (German)','https://bp.com/de_de/germany/home/presse/pressemeldungen/pm-2024-12-18-bp-verkuendet-investitionsentscheidung-fuer-projekt-lingen-green-hydrogen.html')],own='python model.py --tonnes 8000 --mw 100',
 data='`wind_2025.csv`: wind speed in m/s at 100 m over the North Sea (54.0 N, 6.5 E), every hour of 2025 in UTC, ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0\n- `prices_2025.csv`: German day-ahead prices in EUR/MWh, Bundesnetzagentur, SMARD.de, CC BY 4.0. Only used in the two-week comparison',
 rel=['electrolyzer-blocks-wind-following','hydrogen-cavern-storage-value','offshore-wind-hydrogen-water','electrolyzer-day-ahead-market-2025'],skill='EU rules turned into a model, search for the smallest contract, linear programming in GAMS',py=('NumPy',))
k=c['known']
R['hydrogen-cavern-storage-value']=dict(id='C16',page='company-questions-4/',t='What does a hydrogen cavern save, and when is a large one needed?',
 q='A hydrogen store lets electrolyzers run when power is cheap. Is a huge salt cavern worth more than a store for a few days? The model plans 500 MW of electrolyzers for a steady customer with the German power prices of all 8,760 hours of 2025.',
 a=f"For a steady customer, hardly. **A store for 3 days saves {M(k['3']['saved'])} million EUR of power costs per year, a cavern for 230 GWh saves {M(k['cavern']['saved'])} million EUR.** A large cavern is needed for something else: if the same hydrogen is used only in the 1,000 dearest hours of the year, the store must hold {c['dear_hours']['gwh']:.0f} GWh.",
 rows=[('Store','Size','Saved per year, all prices known','Saved per year, only the prices of the day','Times filled per year')]+[({'1':'1 day','3':'3 days','7':'7 days','30':'30 days','cavern':'230 GWh'}[d],f"{x['t']:,.0f} t",f"{M(x['saved'])} million EUR",f"{M(c['day_ahead'][d]['saved'])} million EUR",f"{x['turns']:.0f}") for d,x in k.items()],
 more=f"The extra 250 MW of electrolyzers cost {M(c['plant_eur'])} million EUR per year. This is not yet taken off in the table. If the plant knows only the prices of the day, a store for more than 7 days brings nothing more in this model.",
 how=['A linear program with 35,040 variables plans every hour of the year: make, store, take out.','A second version knows the prices only until the end of the day and plans again every day, 365 times.','A third one finds the smallest store for a customer who needs hydrogen only in the dearest hours.'],
 lim=['Assumed: 54 kWh per kg, 1.5 kWh per kg to fill the store, 1 % loss, 2,000 EUR per kW, 7 % interest and 20 years.','The cost of a cavern comes from a US study, with 1 USD taken as 1 EUR.','Grid fees and the gas that must always stay in the cavern are left out.'],
 src=[SM,('Plan for a cavern in Krummhörn: Uniper','https://www.uniper.energy/energy-storage-uniper/hydrogen-storage/hpc-krummhorn'),('Cost of a cavern: Pacific Northwest National Laboratory','https://www.pnnl.gov/sites/default/files/media/file/Hydrogen_Methodology.pdf')],own='python model.py --days 3',
 data='`prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0',
 rel=['green-hydrogen-hourly-matching','hydrogen-pipeline-repurposing','electrolyzer-day-ahead-market-2025','solar-hydrogen-microgrid-sizing'],skill='linear programming for a full year, planning with limited knowledge of prices, sparse matrices',py=('NumPy','SciPy'))
s=h['store']
R['town-heat-from-cheap-power']=dict(id='C27',page='company-questions-6/',t='How much heat of a town can come from cheap power?',
 q='When wind and sun make power cheap, an electric boiler can heat a town instead of gas. How much heat is that, and how much does a hot water store help? The model uses the German power prices and the temperature in Cottbus for all 8,760 hours of 2025. The town itself is made up.',
 a=f"An electric boiler with 120 MW supplies **{s['0']['share']:.0%} of the heat, and {s['600']['share']:.0%} with a hot water store for 600 MWh**. The cost of energy falls from {s['0']['eur_mwh']:.0f} to {s['600']['eur_mwh']:.0f} EUR per MWh of heat. Gas alone costs {h['gas_only']:.0f} EUR.",
 rows=[('Store','Heat from power','Cost of energy','Heat from power with 30 EUR/MWh of fees','Cost with fees')]+[(('none' if d=='0' else f'{int(d):,} MWh'),f"{x['share']:.0%}",f"{x['eur_mwh']:.1f} EUR/MWh",f"{h['fee_30'][d]['share']:.0%}",f"{h['fee_30'][d]['eur_mwh']:.1f} EUR/MWh") for d,x in s.items()],
 more='A store twice as large brings only 0.4 EUR more.',
 how=['The need for heat follows the mean temperature of each day.','A linear program with 43,800 variables plans the boiler, gas, and the store for every hour of the year.','The last hour is followed by the first one, so that no heat comes for free.'],
 lim=['The town is made up: 190 MW on the coldest day and 561 GWh per year. It is not the plan of a real town.','Assumed: gas 35 EUR/MWh, CO2 80 EUR/t, power at the market price.','All prices are known in advance. The cost of the boiler and the store is left out.'],
 src=[SM,OM],own='python model.py --store 400 --boiler 80 --fee 20',
 data='`prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0\n- `temperature_2025.csv`: air temperature in Cottbus in degrees Celsius, ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0',
 rel=['electrolyzer-waste-heat-district-energy','electrolyzer-grid-reserve-cost','co2-price-investment-gams','electrolyzer-day-ahead-market-2025'],skill='linear programming for a full year, sector coupling of power and heat, sparse matrices',py=('NumPy','SciPy'))
H,G=p['hydrogen'],p['methane']
R['hydrogen-pipeline-repurposing']=dict(id='P33',page='p31-p35/',t='How much hydrogen fits through an old gas pipe?',
 q='Germany wants to use old gas pipes for hydrogen. Their walls are rougher than those of a new pipe, and hydrogen is much lighter than natural gas. How much energy still gets through? The model follows the pressure over 100 km, from 80 to 60 bar.',
 a=f"A repurposed pipe of 0.98 m carries **{H['repurposed']['gw']:.1f} GW of hydrogen, {1-H['repurposed']['gw']/H['new']['gw']:.0%} less than a new one** with {H['new']['gw']:.1f} GW. The same repurposed pipe carries {G['repurposed']['gw']:.1f} GW of methane, so hydrogen brings {1-H['repurposed']['gw']/G['repurposed']['gw']:.0%} less energy.",
 rows=[('Wall of the pipe','Hydrogen','Methane','Speed of the hydrogen at the end')]+[(f'{n} ({r} mm)',f"{H[n]['gw']:.1f} GW",f"{G[n]['gw']:.1f} GW",f"{H[n]['speed_end']:.0f} m/s") for n,r in (('new','0.01'),('repurposed','0.05'),('rough','0.1'))],
 more=f"At a lower pressure, from 60 to 40 bar, the repurposed pipe carries only {p['low_pressure']['gw']:.1f} GW of hydrogen.",
 how=['Darcy-Weisbach with the friction of Colebrook and White, and real gas density from the virial equation.','The density is integrated over the pressure, so the largest flow comes from one equation.','GAMS solves the same pipe as a nonlinear program with 100 segments, and ode45 follows the pressure as a differential equation.'],
 lim=['One straight pipe at 10 degrees Celsius, without compressors, valves or hills.','The roughness of the walls is assumed.','Methane stands for natural gas.','Whether the steel of an old pipe is safe for hydrogen is a different question and not part of this model.'],
 src=[('Gas properties for the comparison: CoolProp','http://www.coolprop.org')],own='python model.py --diameter 0.7 --roughness 0.05',data=None,
 rel=['hydrogen-pipeline-vs-onsite-germany','hydrogen-cavern-storage-value','compressed-hydrogen-bunkering','italy-h2-valley-rail-refueling-opt'],skill='real gas flow, differential equations, nonlinear programming in GAMS with CONOPT and IPOPT',py=('NumPy','SciPy'))
TITLE.update({n:d['t'] for n,d in R.items()})
LOOK={"Python":"3776AB?logo=python&logoColor=white","NumPy":"013243?logo=numpy&logoColor=white","SciPy":"8CAAE6?logo=scipy&logoColor=white","Matplotlib":"11557C","GAMS":"1f5fa8","CPLEX":"052FAD","HiGHS":"2e7d32","CONOPT":"6A1B9A","IPOPT":"AD1457","GNU Octave":"0790C0?logo=octave&logoColor=white","MATLAB":"e16737","CoolProp":"00695C","pytest":"0A9EDC?logo=pytest&logoColor=white","GitHub Actions":"2088FF?logo=githubactions&logoColor=white"}
def badge(n,u,l=None): return f"[![{n}](https://img.shields.io/badge/{('solver-' if n in ('CPLEX','HiGHS','CONOPT','IPOPT') else '')+quote(n)}-{LOOK[n]})]({u})"
NAME={'HIGHS':'HiGHS'}
def readme(n,d):
    rows=json.loads((N/n/'results/checks.json').read_text()); prog=[]
    for r in rows:
        if r['program'] not in prog: prog.append(r['program'])
    cnt=lambda q,x:sum(r['program']==q and r['result']==x for r in rows)
    ok=[q for q in prog if cnt(q,'PASS')]; total=sum(r['result']=='PASS' for r in rows); assert not any(r['result']=='FAIL' for r in rows)
    sol=[NAME.get(q.split()[1],q.split()[1]) for q in ok if q.startswith('GAMS')]
    bd=[badge('Python','model.py')]+[badge(x,'model.py') for x in d['py']]+([badge('HiGHS','https://highs.dev')] if 'SciPy' in d['py'] and 'IPOPT' not in sol and False else [])+[badge('GAMS','gams/model.gms')]+[badge(x,'check.py') for x in sol]+[badge(x,f) for x,f in (('GNU Octave','matlab/check.m'),('MATLAB','matlab/check.m'),('CoolProp','check.py')) if x in ok]+[badge('Matplotlib','figure.py'),badge('pytest','tests/test_model.py'),badge('GitHub Actions','.github/workflows/tests.yml')]
    tab=lambda r:'| '+' | '.join(r)+' |'
    table='\n'.join([tab(d['rows'][0]),'|'+'---|'+'---:|'*(len(d['rows'][0])-1)]+[tab(x) for x in d['rows'][1:]])
    li=lambda x:'\n'.join('- '+y for y in x)
    page=WEB+d['page']; a='#'+d['id'].lower()
    lic='My code and text: [MIT licence](LICENSE). '+('The data in `data/` belongs to its sources and is shared under CC BY 4.0.' if d['data'] else '')
    checks='\n'.join(tab((q,str(cnt(q,'PASS')))) if cnt(q,'PASS') else tab((q,'not run yet')) for q in prog)
    return f"""# {d['t']}

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects]({GH}energy-modelling-projects) · [Website]({WEB}) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests]({GH}{n}/actions/workflows/tests.yml/badge.svg)]({GH}{n}/actions/workflows/tests.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8115--8099-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0009-8115-8099)
[![Portfolio]({WEB}badge.svg)]({WEB})

{chr(10).join(bd)}

{d['q']}

**Answer:** {d['a'][0]+d['a'][1:]}

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English]({page}{a}) · [Deutsch]({page}de/{a}) · [Italiano]({page}it/{a}) · [ਪੰਜਾਬੀ]({page}pa/{a})

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

{table}

{d['more']}

**Skills shown here:** {d['skill']}.

## How the model works

{chr(10).join(f'{i+1}. {x}' for i,x in enumerate(d['how']))}

Every assumed value is marked with BOUND in [model.py](model.py).

## Run it

```sh
python -m pip install -r requirements.txt
python model.py
python check.py
python -m pytest -q
```

Try your own values:

```sh
{d['own']}
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. {total} comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
{checks}

GAMS solves {'the whole pipe' if n.startswith('hydrogen-pipe') else 'two weeks, because this fits into a small licence'}. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

{li(d['lim'])}
{f'''
## Data

- {d['data']}
''' if d['data'] else ''}
## Sources

{li(f'[{x}]({u})' for x,u in d['src'])}

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

{li(f'[{TITLE[x]}]({GH}{x})' for x in d['rel'])}
- [All my projects]({GH}energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue]({GH}{n}/issues/new) or [write to me from my website]({WEB}#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

{lic}
""".replace('\n\n\n','\n\n')
def wf(n):
    cp=' CoolProp' if 'repurposing' in n else ''
    return f"""name: Tests
on: [push, pull_request, workflow_dispatch]
permissions:
  contents: read
jobs:
  test:
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest]
    runs-on: ${{{{ matrix.os }}}}
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v5
      - uses: actions/setup-python@v6
        with:
          python-version: "3.13"
      - run: pip install -r requirements.txt
      - run: python -m pytest -q
  octave:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v5
      - uses: actions/setup-python@v6
        with:
          python-version: "3.13"
      - run: pip install -r requirements.txt{cp}
      - run: sudo apt-get update && sudo apt-get install -y --no-install-recommends octave
      - run: python check.py --dry | tee check.txt
      - run: grep -q "PASS GNU Octave" check.txt && ! grep -q "^FAIL" check.txt
"""
for n,d in R.items():
    P=N/n
    (P/'README.md').write_text(readme(n,d)); (P/'.github/workflows/tests.yml').write_text(wf(n))
    (P/'requirements.txt').write_text('numpy>=2.0\n'+('scipy>=1.13\n' if 'SciPy' in d['py'] else '')+'matplotlib>=3.8\npytest>=8\n')
    for f in ('LICENSE','CONTRIBUTING.md','SECURITY.md'): shutil.copy(OLD/f,P/f)
    (P/'LICENSE').write_text((P/'LICENSE').read_text().replace('2026 Rajat','2027 Rajat'))
    (P/'.gitignore').write_text('__pycache__/\n.pytest_cache/\n.venv/\n*.lst\n*.log\n.DS_Store\n')
    (P/'CITATION.cff').write_text(f'''cff-version: 1.2.0
message: "If you use this work, please cite it as below."
type: software
title: "{d['t']}"
authors:
  - family-names: Kumar
    given-names: Rajat
    orcid: "https://orcid.org/0009-0009-8115-8099"
license: MIT
repository-code: "{GH}{n}"
url: "{WEB}{d['page']}#{d['id'].lower()}"
date-released: 2027-01-02
''')
    if d['data']: (P/'data/README.md').write_text('# Data\n\n- '+d['data']+'\n\nThe columns were taken from the sources without a change of the values.\n')
    else: shutil.rmtree(P/'data',ignore_errors=True)
json.dump({n:d['t'] for n,d in R.items()},open('/home/user/new_titles.json','w'))
