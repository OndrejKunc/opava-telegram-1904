"""Does the comparison actually eliminate any extra tuples in this list?"""
from challenge import windows, panels, cuts
from grid import search

def alternatives(order,limit):
    found=set()
    def visit(step,key,t):
        i=order[step]
        for word in panels[i]:
            for d in cuts(windows[i],word,key,limit=limit):
                t[i]=word
                if step+1==len(order):
                    found.add(tuple(t))
                    break
                else:
                    visit(step+1,d,t)
    visit(0,{'522':'von'},['-']*5)
    return found

if __name__=='__main__':
    for limit in (2,None):
        compared=set(search(limit))
        print('Ablation under cap',limit)
        for omit in (None,0,1,2,3,4):
            order=[i for i in [3,0,2,1,4] if i!=omit]
            raw=alternatives(order,limit)
            assert all(tuple(x if j!=omit else '-' for j,x in enumerate(w)) in raw for w in compared)
            print('1904 only, omit',omit,'accepted',len(raw),'distinct values by slot',
                  [len(set(w[i] for w in raw)) for i in range(5)])
            if omit is None: print('lost with comparison',sorted(raw-compared)[:10])
