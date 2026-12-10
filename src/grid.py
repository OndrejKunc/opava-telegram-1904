"""Enumerate the complete Cartesian product with exact constraint pruning."""
from math import prod
from collections import Counter
from challenge import a,b,base,panels,windows,cuts,gloss_sets,matching_prefixes
from unanchored import align,gloss_words

def search(limit):
    tails=gloss_sets()
    assert {q[0] for q in tails}=={'von'}
    assert all('von' not in w for panel in panels[:2] for w in panel)
    # Anchoring 522 to the only 'von' in the proposed opening follows from
    # the normalized comparison. Other word positions are fixed assumptions.
    order=(3,0,2,1,4)
    solutions={}
    progress=Counter()
    def visit(step,key,words):
        slot=order[step]
        for word in panels[slot]:
            for d in cuts(windows[slot],word,key,limit=limit):
                progress[step]+=1
                words[slot]=word
                if step==3 and not matching_prefixes(d,tails):
                    continue
                if step==4:
                    solutions.setdefault(tuple(words),d)
                else:
                    visit(step+1,d,words)
    visit(0,{'522':'von'},[None]*5)
    assert tuple(base) in solutions
    # Independent end-to-end witness check on all 28 symbols of the gloss.
    for words,d in solutions.items():
        assert next(align(b,gloss_words(False,'reis'),d,False,True),None)
        for word,window in zip(words,windows):
            assert ''.join(d[c] for c in window)==word
    print('cap',limit,'candidate tuples',prod(map(len,panels)),'accepted tuples',len(solutions))
    print('partial cuts after via, title, family, origin, destination:', [progress[i] for i in range(5)])
    for i in range(5):
        print('slot',i,sorted({w[i] for w in solutions}))
    for words in sorted(solutions):
        print(' '.join(words))
    return solutions

if __name__=='__main__':
    search(2)
    search(None)
