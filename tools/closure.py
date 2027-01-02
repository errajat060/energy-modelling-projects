"""python3 closure.py <set> <function…>: prints the constants and functions that these functions need, in the order of the file."""
import ast, sys
from pathlib import Path
def closure(path, roots):
    src=Path(path).read_text(); tree=ast.parse(src); L=src.split('\n'); items={}
    for n in tree.body:
        names=[n.name] if isinstance(n,(ast.FunctionDef,ast.ClassDef)) else [x.id for t in getattr(n,'targets',[]) for x in ast.walk(t) if isinstance(x,ast.Name)]
        for k in names: items[k]=n
    need,todo=set(),list(roots)
    while todo:
        k=todo.pop()
        if k in need or k not in items: continue
        need.add(k); todo+=[x.id for x in ast.walk(items[k]) if isinstance(x,ast.Name)]
    seen=[]
    for n in tree.body:
        if any(items.get(k) is n for k in need): seen.append('\n'.join(L[n.lineno-1:n.end_lineno]))
    return seen
if __name__=='__main__': print('\n'.join(closure(f'/home/user/wt-main/studies/{sys.argv[1]}/models.py',sys.argv[2:])))
