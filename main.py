"""Validate fictional tender eligibility rule identifiers, dependency references and cyclic prerequisite chains."""
import argparse, json, math, re
from pathlib import Path

def require(ok):
    if not ok: raise ValueError('Invalid input schema or value')

def integer(x, low=0, high=10**12):
    require(type(x) is int and low <= x <= high)
    return x

def label(x):
    require(isinstance(x,str) and 0 < len(x) <= 200 and x.strip()==x and all(c.isprintable() for c in x))
    return x

def rows(x, maximum=10000):
    require(isinstance(x,list) and len(x)<=maximum)
    return x

def fields(x, keys):
    require(isinstance(x,dict) and set(x)==set(keys.split()))
    return x

from collections import deque

def analyze(p):
    fields(p,'rules'); graph={}
    for r in rows(p['rules'],2000):
        fields(r,'id requires'); k=label(r['id']); require(k not in graph)
        dep=[label(x) for x in rows(r['requires'],2000)];require(len(set(dep))==len(dep));graph[k]=dep
    unknown=sorted([k,d] for k,ds in graph.items() for d in ds if d not in graph)
    # Topological order covers known dependency edges; unresolved references reported separately.
    degree={k:sum(d in graph for d in ds) for k,ds in graph.items()}; children={k:[] for k in graph}
    for k,ds in graph.items():
        for d in ds:
            if d in graph:children[d].append(k)
    q=deque(sorted(k for k,v in degree.items() if v==0));order=[]
    while q:
        k=q.popleft();order.append(k)
        for child in sorted(children[k]):
            degree[child]-=1
            if degree[child]==0:q.append(child)
    blocked=sorted(k for k,v in degree.items() if v)
    return {'unknown_references':unknown,'cycle_or_dependent_rules':blocked,'valid':not unknown and not blocked,'topological_order':order}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        require(args.input.is_file())
        with args.input.open('rb') as f: data=f.read(4_000_001)
        require(len(data)<=4_000_000)
        result=analyze(json.loads(data))
        print(json.dumps(result,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OSError,OverflowError,RecursionError):
        parser.exit(2,'Invalid input\n')
if __name__=='__main__': main()
