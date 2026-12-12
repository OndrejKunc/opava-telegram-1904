"""Opava / Troppau. Independent consistency tests, Python >= 3.10, offline."""
from collections import Counter
from csv import DictReader
from pathlib import Path
import sys

from unanchored import align as align_words, gloss_words

DATA = Path(__file__).resolve().parents[1] / 'data'
A, B = [(DATA / filename).read_text(encoding='utf-8').split()
        for filename in ('target.txt', 'comparison.txt')]
N = [v for v in A if v.isdigit()]
counts = Counter(A+B)
assert len(N)==52 and len(B)==28
assert [v for v in A if not v.isdigit()]==['und','morgens','nach','ersuche']


def align(codes, text, key, unique=True):
    """Enumerate all within-word cuts for a proposed multiword plaintext."""
    return align_words(codes, text.split(), key, unique)


def render(key, codes):
    return '|'.join(key[i] for i in codes)


def bind(key, codes, parts):
    d = key.copy()
    for c,v in zip(codes,parts.split(),strict=True):
        assert d.setdefault(c,v)==v
    assert len(set(d.values()))==len(d)
    return d


def base_key():
    # Assume the title, origin, family and intermediate stop. No assignment
    # here for any of the three codes before Kinder or the destination.
    key = bind({}, N[:14], 'k r o n p r in z von s a ch s en')
    key = bind(key, N[17:21], 'k in de r')
    return bind(key, N[37:42], 'r u t t ka')


def frequency(path=None):
    # Modern subtitle vocabulary is a diagnostic only, never training data.
    f = DATA / 'lexicon.tsv'
    with f.open(encoding='utf-8') as stream:
        subset = {r['word']: (r['rank'],r['count']) for r in DictReader(stream,delimiter='\t')}
    if path:
        import hashlib
        data = Path(path).read_bytes()
        digest = hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
        assert digest=='f4addcc9aafb4ddf710cc20694f2cfd90283a775'
        full = {word:(str(i),count) for i,(word,count) in
                enumerate((row.rsplit(' ',1) for row in data.decode().splitlines()),1)}
        assert all(full.get(w,('-','-'))==pair for w,pair in subset.items())
    return {w for w, (rank, _) in subset.items() if rank != '-'}, set(subset)


def compare(vocab, checked):
    # Do not impose the split in verdächtige or assign 779 ahead of time.
    for when in ['gleichen tags','gleichentags']:
        for same in ['reis','reise','reisen','reist']:
            gloss = gloss_words(when == 'gleichentags', same)
            opts = list(align_words(B, gloss, base_key(), True))
            mandatory = {c:opts[0][c] for c in B if len({k[c] for k in opts})==1}
            assert mandatory['779']=='überwachen' and mandatory['193']==same
            assert mandatory['488']=='und'
            print(when, same, len(opts), '779 =', mandatory['779'])
            if when=='gleichen tags' and same=='reis':
                totals = Counter(k['836'] + k['607'] for k in opts)
                print('836+607 without imposing Personen in 1904:', totals)
                assert totals == {'personen': 516, 'onen': 98, 'rsonen': 91, 'sonen': 91}
                strings = set(totals)
                assert strings & vocab == {'personen'}
                relaxed = list(align_words(B, gloss, base_key(), False))
                assert len(relaxed) == 3288
                extra = {k['836']+k['607'] for k in relaxed}
                assert strings <= extra <= checked
                assert all(k['488'] != 'und' for k in relaxed
                           if k['836'] + k['607'] == 'überwachen')
                print('Relaxed:',len(relaxed),'listed strings:',sorted(extra & vocab))
                assert 'überwachen' in extra & vocab
                print('Fixed in 1915 under the model:',mandatory)
                assert len(opts)==796
    # Independent check on the hinge: the last number of the family word
    # is also the first of Ruttka. No assumptions about cuts inside family.
    route = list(align(N[37:42],'ruttka',{}))
    assert len(route)==1 and route[0]['586']=='r'
    titles = list(align(N[:8],'kronprinz',{},False))
    assert len(titles)==2 and all(d['586']=='r' for d in titles)
    print('Kronprinz on its own:', [render(k,N[:8]) for k in titles])
    for unique in (False,True):
        for phrase in ['mit fünf seiner kinder','mit seinen fünf kindern',
                       'nebst fünf seiner kinder','samt fünf seiner kinder',
                       'mit seinen fünf kinder','und seine fünf kinder']:
            # Recompute ALL cuts and boundaries through the first plain und.
            # No letter or other word is assigned to any group beforehand.
            opts = list(align(N[:21],'kronprinz von sachsen '+phrase,{},unique))
            assert bool(opts)==phrase.endswith('kinder')
            if phrase=='mit fünf seiner kinder':
                anchored = [k for k in opts if k['522']=='von']
                assert len(anchored)==4
                assert {render(k,N[14:17]) for k in anchored}=={'mit|fünf|seiner'}
                print('with 522=von:', len(anchored), 'fits, all mit|fünf|seiner')
            print('distinct:',unique, phrase, len(opts))
    assert all(counts[x] == 1 for x in N[14:17])
    print('family window multiplicities:',[(x,counts[x]) for x in N[14:17]])


def places(vocab, checked):
    # Never assume that all historical spellings are interchangeable.
    key = base_key()
    for name in ['tatrafüred','tatrafured','tatrafuered','tátrafüred','ó-tátrafüred',
                 'tátraháza','tatraháza','tatrahaza','tátra-lomnic',
                 'tatralomnic','tatralomnicz','tatralomnitz','tatraszeplak']:
        seq = name.replace('-','')
        codes = N[42:49]
        opts = list(align(codes,seq,key))
        short = [render(d,codes) for d in opts if all(len(d[x])<=2 for x in codes)]
        relaxed = list(align(codes,seq,key,False))
        if name=='tatrahaza':
            assert not opts and relaxed
        if name=='tatralomnic':
            assert short==['t|a|t|ra|lo|mn|ic']
        if name=='tatrafüred':
            assert len(short)==2
        print(name,'distinct / with homophones:',len(opts),len(relaxed),'distinct cap 2:',short)
    station = list(align(N[32:34],'oderberg',key))
    assert len(station)==6
    print('If 899 390 = Oderberg:',[render(d,N[32:34]) for d in station])
    assert {d[x] for d in station for x in N[32:34]} <= checked
    lexical = [render(d,N[32:34]) for d in station if all(d[x] in vocab for x in N[32:34])]
    assert lexical==['oder|berg']
    print('If both parts are listed:',lexical)


def witnesses():
    # These are counterexamples, NOT recovered texts. Candidate readings
    # use a common normalized reis, not a purported literal German sentence.
    key = bind(base_key(),B,'heute abends trifft de u t sch er kaiser teschen ein und '
               'reis gleich en tags zurück verdächt i ge person en überwachen und von reis zurück halten')
    key = bind(key,N[14:17],'mit fünf seiner')
    key = bind(key,N[21:26],'acht person en ge folge')
    key = bind(key,N[26:32],'am 9 juli 1 uhr 15')
    key = bind(key,N[32:37],'oder berg durch reis über')
    key = bind(key,N[42:49],'t a t ra f ür ed')
    assert all(x in key for x in N[:49]+B) and not set(N[49:])&set(key)
    assert all(counts[x]==1 for x in N[49:])
    print('One fixed dictionary before ersuche:',render(key,N[:49]))
    print('Three actions with identical prefix and hypothetical signature:')
    for action in ['bericht','vorsorge','überwachung']:
        other = bind(key,N[49:],f'um {action} thun')
        assert len(other)==len(set(N+B)) and render(other,B)==render(key,B)
        print(render(other,N[49:]))
    for action in ['um sofortigen bericht','um entsprechende vorsorge','um unauffällige überwachung']:
        other = bind(key,N[49:],action)
        assert len(other)==len(set(N+B))
        print('No signature:',render(other,N[49:]))
    # Homophones, irregular spelling and paraphrase can defeat the
    # absence test. Optimally reusing known entries is an extra assumption.
    assert '779' not in N and '836' not in N[-3:]
    assert not list(align(N[-3:],'verdächtige personen überwachen',key))
    assert list(align(N[-3:],'verdächtige personen überwachen',key,False))
    print('Two different 1904 codes for a whole um at the clock and the request?')
    trial = {x:y for x,y in key.items() if x not in N[26:32]}
    trial = bind(trial,N[26:32],'9 juli um 1 uhr 15')
    assert not list(align(N[-3:],'um sofortigen bericht',trial))
    assert list(align(N[-3:],'um sofortigen bericht',trial,False))
    print('Not with one code per entry, yes with homophones.')
    # Conditional signature test (do not posit that the surname was sent).
    for size in (1,2,3):
        codes = N[-size:]
        print('Thun on last',size,[render(d,codes) for d in align(codes,'thun',key)])


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Run without -O')
    vocab, checked = frequency(sys.argv[1] if len(sys.argv)>1 else None)
    compare(vocab, checked)
    places(vocab, checked)
    witnesses()
