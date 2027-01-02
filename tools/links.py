"""Related projects in the README of every project repository. Run again when a new repository exists."""
import re, subprocess, sys
from pathlib import Path
exec(Path('/home/user/new_readme.py').read_text().split("R={}")[0])
NEW=json.loads(Path('/home/user/new_titles.json').read_text())|json.loads(Path('/home/user/new_titles2.json').read_text())|json.loads(Path('/home/user/new_titles3.json').read_text())
LIVE=set(Path('/home/user/live.txt').read_text().split())
TITLE.update(NEW); TITLE.update({'high-pressure-aem-stack-design':'Does high pressure in an AEM stack make hydrogen cheaper?','hydrogen-dri-steel-balance':'How much electricity does iron from hydrogen need?','metal-hydride-compressor-screening':'Can waste heat compress hydrogen without moving parts?','risk-averse-investment-planner-gams':'What does it cost to avoid the worst case when demand is unknown?'})
REL={
'electrolyzer-day-ahead-market-2025':['electrolyzer-grid-reserve-cost','hydrogen-cavern-storage-value','pem-electrolyzer-model','co2-price-investment-gams'],
'hydrogen-pipeline-vs-onsite-germany':['hydrogen-pipeline-repurposing','hydrogen-cavern-storage-value','italy-h2-valley-rail-refueling-opt','solar-hydrogen-microgrid-sizing'],
'metal-hydride-compressor-screening':['compressed-hydrogen-bunkering','electrolyzer-waste-heat-district-energy','italy-h2-valley-rail-refueling-opt'],
'alkaline-electrolysis-plant-balance':['electrolyzer-blocks-wind-following','pem-electrolyzer-model','electrolyzer-waste-heat-district-energy'],
'high-pressure-aem-stack-design':['pem-electrolyzer-model','compressed-hydrogen-bunkering','hydrogen-pipeline-repurposing'],
'pem-electrolyzer-model':['electrolyzer-blocks-wind-following','electrolyzer-grid-reserve-cost','high-pressure-aem-stack-design','alkaline-electrolysis-plant-balance','electrolyzer-day-ahead-market-2025'],
'co2-price-investment-gams':['risk-averse-investment-planner-gams','town-heat-from-cheap-power','electrolyzer-day-ahead-market-2025'],
'risk-averse-investment-planner-gams':['co2-price-investment-gams','town-heat-from-cheap-power','electrolyzer-day-ahead-market-2025'],
'italy-h2-valley-rail-refueling-opt':['hydrogen-pipeline-vs-onsite-germany','hydrogen-pipeline-repurposing','compressed-hydrogen-bunkering','metal-hydride-compressor-screening'],
'solar-hydrogen-microgrid-sizing':['hydrogen-cavern-storage-value','green-hydrogen-hourly-matching','hydrogen-pipeline-vs-onsite-germany'],
'compressed-hydrogen-bunkering':['hydrogen-pipeline-repurposing','metal-hydride-compressor-screening','italy-h2-valley-rail-refueling-opt'],
'offshore-wind-hydrogen-water':['green-hydrogen-hourly-matching','electrolyzer-blocks-wind-following','pem-electrolyzer-model','alkaline-electrolysis-plant-balance'],
'hydrogen-dri-steel-balance':['green-hydrogen-hourly-matching','hydrogen-pipeline-repurposing','hydrogen-pipeline-vs-onsite-germany','alkaline-electrolysis-plant-balance'],
'electrolyzer-waste-heat-district-energy':['town-heat-from-cheap-power','alkaline-electrolysis-plant-balance','metal-hydride-compressor-screening']}
for k,v in {'metal-hydride-compressor-screening':['metal-hydride-tank-heat-transfer'],'compressed-hydrogen-bunkering':['metal-hydride-tank-heat-transfer','hydrogen-truck-station-queue'],'electrolyzer-waste-heat-district-energy':['metal-hydride-tank-heat-transfer'],
'italy-h2-valley-rail-refueling-opt':['italy-hydrogen-pipeline-compressors','hydrogen-truck-station-queue'],'hydrogen-pipeline-vs-onsite-germany':['hydrogen-pipeline-waiting-cost'],'electrolyzer-day-ahead-market-2025':['electrolyzers-power-grid-congestion','hydrogen-pipeline-waiting-cost'],
'co2-price-investment-gams':['backup-plant-wind-solar-battery'],'risk-averse-investment-planner-gams':['backup-plant-wind-solar-battery','hydrogen-pipeline-waiting-cost'],'solar-hydrogen-microgrid-sizing':['backup-plant-wind-solar-battery'],'offshore-wind-hydrogen-water':['electrolyzers-power-grid-congestion'],'pem-electrolyzer-model':['electrolyzers-power-grid-congestion']}.items(): REL[k]=v+REL[k]
for k,v in {'electrolyzer-day-ahead-market-2025':['electrolyzer-size-and-oxygen'],'pem-electrolyzer-model':['electrolyzer-size-and-oxygen'],'alkaline-electrolysis-plant-balance':['electrolyzer-size-and-oxygen'],'compressed-hydrogen-bunkering':['hydrogen-truck-liquid-or-gas','hydrogen-forklift-station-buffer'],
'hydrogen-pipeline-vs-onsite-germany':['hydrogen-truck-liquid-or-gas'],'italy-h2-valley-rail-refueling-opt':['hydrogen-gas-network-blending','hydrogen-truck-liquid-or-gas'],'solar-hydrogen-microgrid-sizing':['hydrogen-gas-network-blending'],'offshore-wind-hydrogen-water':['offshore-wind-surplus-steam'],
'electrolyzer-waste-heat-district-energy':['offshore-wind-surplus-steam'],'co2-price-investment-gams':['offshore-wind-surplus-steam']}.items(): REL[k]=v+REL[k]
A,B='<!-- related -->','<!-- /related -->\n\n'
def block(r):
    rows=[x for x in REL[r] if x not in NEW or x in LIVE]
    return f"{A}\n## Related projects\n\n"+''.join(f'- [{TITLE[x]}]({GH}{x})\n' for x in rows)+f'- [All my projects]({GH}energy-modelling-projects)\n{B}'
def put(r,t):
    if A in t: return t[:t.index(A)]+block(r)+t[t.index(B)+len(B):]
    i=t.index('\n## Questions and thanks')+1; return t[:i]+block(r)+t[i:]
if __name__=='__main__':
    g=lambda r,*a: subprocess.run(['git','-C',f'/home/user/{r}',*a],check=True,capture_output=True,text=True).stdout.strip()
    for r in REL:
        b=next(x for x in ('main','master') if subprocess.run(['git','-C',f'/home/user/{r}','fetch','-q','origin',x],capture_output=True).returncode==0)
        g(r,'switch','-qC','claude/related','FETCH_HEAD','--no-track'); p=Path(f'/home/user/{r}/README.md'); t=p.read_text(encoding='utf-8'); n=put(r,t)
        if n==t: print(r,b,'same'); continue
        p.write_text(n,encoding='utf-8',newline=''); print(r,b,g(r,'diff','--stat').split('\n')[-1])
