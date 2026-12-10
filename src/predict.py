"""Generate a blind partial reading for historical three-digit telegrams."""
from pathlib import Path
import csv, re, sys, hashlib
root = Path(__file__).resolve().parents[1]
def predict(path, provisional):
    with (root/'data/predictions.tsv').open(encoding='utf-8') as file:
        key={r['code']:r['fragment'] for r in csv.DictReader(file,delimiter='\t')
             if provisional or r['status']=='core'}
    raw=Path(path).read_bytes()
    print('sha256',hashlib.sha256(raw).hexdigest())
    text=raw.decode('utf-8-sig')
    if any(any(c.isdigit() for c in tok) and not re.fullmatch('[0-9]{3}',tok)
           for tok in text.split()):
        raise ValueError('Separate groups with spaces. Preserve leading zeros. Omit headers and punctuation.')
    seen=[]
    for line in text.splitlines():
        bits=[]
        for tok in line.split():
            if tok.isdigit():
                seen.append(tok)
                bits.append(key.get(tok,'['+tok+']'))
            else:
                bits.append('<'+tok+'>')
        print(' | '.join(bits))
    print('Distinct hits',sorted(set(seen)&key.keys()),'occupied slots',sum(c in key for c in seen),'of',len(seen))
if __name__=='__main__':
    if len(sys.argv) not in [2,3] or len(sys.argv)==3 and sys.argv[2]!='--extended':
        sys.exit('Usage: python3 src/predict.py PATH [--extended]')
    predict(sys.argv[1],len(sys.argv)==3)
