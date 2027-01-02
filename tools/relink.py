import subprocess
from pathlib import Path
H=Path('/home/user')
g=lambda d,*a: subprocess.run(['git','-C',str(d),*a],check=True,capture_output=True,text=True).stdout
for base in ('new','new2','new3','new4'):
    for src in sorted((H/base).iterdir()):
        d=H/src.name
        if not (src/'.git').exists(): continue
        g(d,'fetch','-q','origin','main'); assert g(d,'rev-parse','HEAD')==g(d,'rev-parse','origin/main') or print('behind',d.name)
        full=g(src,'show','HEAD:README.md'); now=(d/'README.md').read_text()
        if full==now: print('same',d.name); continue
        a,b=now.split('\n'),full.split('\n'); lost=[x for x in a if x not in b]; new=[x for x in b if x not in a]
        print(d.name,'+',len(new),'lost:',lost[:3])
        if not lost and all(x.startswith('- [') for x in new): (d/'README.md').write_text(full)
        else: print('   LOOK',new[:3])
