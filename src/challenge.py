"""Finite counterexample search on two historical transcripts. No external data or packages."""
from collections import Counter
from pathlib import Path
from itertools import product
from unanchored import align, gloss_words, solve_free

folder = Path(__file__).resolve().parents[1] / 'data'
a, b = [(folder / f'{name}.txt').read_text(encoding='utf-8').split()
        for name in ('target','comparison')]
counts = Counter(c for c in a+b if c.isdigit())
shared = set(a)&set(b)
assert len(shared)==8 and len(b)==28 and sum(c.isdigit() for c in a)==52
assert [a[i] for i in [21,33,44,52]]==['und','morgens','nach','ersuche']
windows = (a[:8],a[9:14],a[17:21],a[39:44],a[45:52])
base = ['kronprinz','sachsen','kinder','ruttka','tatrafüred']
panels = [
 'kronprinz kronprinzessin kronprinzen kronprinzpaar erzherzog erzherzogin kaiser kaiserin prinzessin königin thronfolger könig grossherzog großherzog fürst fürstin herzog herzogin minister ministerpräsident statthalter landespräsident polizeipräsident anarchist gräfin graf baron freiherr',
 'sachsen preussen preußen bayern württemberg baden hessen mecklenburg österreich ungern ungarn serbien bulgarien russland rumänien schweden italien spanien portugal england belgien dänemark griechenland montenegro norwegen schlesien toskana oldenburg luxemburg montignoso rochwitz',
 'kinder kindern söhne söhnen töchter töchtern familie gemahlin gemahl frau mutter vater eltern gattin begleiter gefolge schwester bruder brüder diener minister offizier wagen personen reise gepäck',
 'ruttka rutka vrútky oderberg mährischostrau ostrau troppau teschen prerau brünn wien krakau kaschau budapest poprad poprád popradfelka szenitz sillein zsolna lundenburg oderfurt friedek freistadt ratibor breslau annaberg myslowitz innsbruck prag dzieditz karwin schwarzenberg marienbad',
 'tatrafüred tatraháza tatralomnicz tatralomnitz tatraszéplak schmecks altschmecks ótatrafüred neuschmecks starýsmokovec poprad poprád popradfelka ruttka kaschau csorba késmárk zakopane teschen wien karlsbad marienbad badischl salzburg dresden budapest berlin prag breslau oderberg krakau'
]
panels = [p.split() for p in panels]
assert all(len(p)==len(set(p)) and word in p for word,p in zip(base,panels))

def cuts(codes,word,key,unique=False,limit=None):
    if len(word)<len(codes) or limit and len(word)>len(codes)*limit:
        return
    for d in align(codes,[word],key,unique):
        if not limit or all(len(d[c])<=limit for c in codes):
            yield d

# Enumerate only values of shared codes derived from the historical gloss.
# No named entity from 1904 is fed to solve_free here.
def gloss_sets():
    tail = solve_free(b,False,'reis',False)
    assert all(d['488'] in {'und','nd','d'} for d in tail)
    return {(d['522'],d['607'],d['488']) for d in tail}

def matching_prefixes(d, tails):
    for von,en,and_piece in tails:
        if (d['522'],d['607'])!=(von,en):
            continue
        partial='und'[:-len(and_piece)]
        pre=gloss_words(False,'reis')[:7]+([partial] if partial else [])
        if next(align(b[:11],pre,d,False,True),None):
            return True
    return False

# Each change below holds the other four slots and the word von fixed,
# but lets ALL internal cuts be re-estimated. Only project codes relevant
# to subsequent constraints. No length cap on ordinary 1915 words.
def one_change(i,limit,tails):
    states=[{'522':'von'}]
    for j in [3,2,1,0,4]:
        if i!=j:
            states=[out for k in states for out in cuts(windows[j],base[j],k,limit=limit)]
    remain=set(windows[i])|shared
    states=[dict(t) for t in {tuple(sorted((c,v) for c,v in k.items() if c in remain)) for k in states}]
    answers={}
    for word in panels[i]:
        for d in (out for k in states for out in cuts(windows[i],word,k,limit=limit)):
            if matching_prefixes(d,tails):
                answers[word]='|'.join(d[c] for c in windows[i])
                break
    return answers

def witness():
    # Entire normalized 1915 message, 30 core slots plus 6 provisional slots in 1904.
    fixed={}
    def add(codes,parts):
        for c,p in zip(codes,parts.split(),strict=True):
            assert fixed.setdefault(c,p)==p
    add(b, 'heute abends trifft de u t sch er kaiser teschen ein und reis gleich en tags zurück verdächt i ge person en überwachen und von reis zurück halten')
    add(a[:14], 'k r o n p r in z von s a ch s en')
    add(a[17:21], 'k in de r')
    add(a[22:27], 'acht person en ge folge')
    add(a[39:44], 'r u t t ka')
    assert len(set(fixed.values()))==len(fixed)
    assert all(counts[c]==1 for c in a[48:52]+[a[7]])
    assert ''.join(fixed[c] for c in b)==''.join(gloss_words(False,'reis'))
    for dest in panels[4][:5]:
        for limit in [None,2]:
            options=list(cuts(windows[4],dest,fixed,True,limit))
            print('distinct fixed witness',dest,limit,len(options),
                  '|'.join(options[0][c] for c in windows[4]) if options else '-')
            if dest in ('tatrafüred','tatraháza'):
                assert options
    # Change one singleton without affecting any shared value or 1915.
    for title in ('kronprinz','kronprinzessin','kronprinzpaar'):
        d=dict(fixed)
        d['493']=title[8:]
        assert ''.join(d[c] for c in a[:8])==title and len(set(d.values()))==len(d)
        print('singleton 493:',title,d['493'])
    return fixed

if __name__=='__main__':
    print('Single-use numeric positions in 1904 across both documents:',sum(counts[c]==1 for c in a))
    print('Single-use among 30 core positions:',[c for c in a[:14]+a[17:21]+a[39:44]+a[45:52] if counts[c]==1])
    print('Comparison forms, joined time, number of feasible central maps')
    for joined,form in product((False,True),(None,'reis','reise','reist','reisen')):
        found=solve_free(b,joined,form,False)
        print(form or 'literal',joined,len(found))
        assert bool(found)==bool(form)
    tails=gloss_sets()
    for limit in (2,None):
        for i,col in enumerate(panels):
            result=one_change(i,limit,tails)
            assert base[i] in result
            print('limit',limit,'slot',base[i],'panel',len(col),'passed',sorted(result))
    witness()
