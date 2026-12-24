"""Read instructions from the named file and compare all integer components."""
import sys
def verify(path):
    values=[0]
    counts={}
    failures=set()
    with open(path) as source:
        for line in source:
            op,a,b=map(int,line.split())
            if op<0:
                counts[-op]=counts.get(-op,0)+1
                if values[a]!=values[b] and op not in failures:
                    print('Mismatch',-op,counts[-op],values[a],values[b],file=sys.stderr)
                    failures.add(op)
            elif op==0: values.append(a)
            elif op==1: values.append(values[a]+values[b])
            elif op==2: values.append(values[a]*values[b])
            else: raise ValueError('Unknown operation')
    if failures or not counts: raise SystemExit(1)
    for n,count in sorted(counts.items()): print(n,count)
if __name__=='__main__': verify(sys.argv[1])
