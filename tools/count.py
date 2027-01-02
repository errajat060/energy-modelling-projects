"""Counts the languages of all live repositories with the GitHub list and saves site/github_languages.json in the portfolio worktree."""
import json, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
L=Path('/home/user/live.txt').read_text().split()
def q(r): return json.loads(subprocess.run(['gh','api',f'repos/errajat060/{r}/languages'],check=True,capture_output=True,text=True).stdout)
with ThreadPoolExecutor(6) as e: D=list(e.map(q,L))
c=lambda k: sum(k in d for d in D)
o={'repositories':len(L),'GAMS':c('GAMS'),'MATLAB':c('MATLAB'),'Python':c('Python'),'TeX':c('TeX'),'Jupyter Notebook':c('Jupyter Notebook')}
Path('/home/user/wt-main/site/github_languages.json').write_text(json.dumps(o,indent=1)+'\n'); print(o)
import re
p=Path('/home/user/wt-main/README.md'); t=p.read_text(); n=o['repositories']
for a,b in ((r'Counted on \d+ public',f'Counted on {n} public'),(r'- GAMS: in \d+ of \d+ repositories',f"- GAMS: in {o['GAMS']} of {n} repositories"),(r'- MATLAB: in \d+ of \d+',f"- MATLAB: in {o['MATLAB']} of {n}"),(r'- Python: in all \d+',f'- Python: in all {n}'),(r'- TeX \(papers\): in \d+',f"- TeX (papers): in {o['TeX']}"),(r'- Jupyter Notebook: in \d+',f"- Jupyter Notebook: in {o['Jupyter Notebook']}")):
    t,k=re.subn(a,b,t); assert k==1,(a,k)
p.write_text(t)
