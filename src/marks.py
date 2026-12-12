"""Measure pencil marks on the Karban photograph. Optional: NumPy and Pillow."""
from pathlib import Path
import hashlib
import sys

import numpy as np
from PIL import Image

# Full source link and limitations in UPDATE.md. Coordinates in the
# 1200 x 970 news photograph, not the exhibition PDF, (0,0) upper left.
SHA = '75f24f48357ccb064ef035e29690101db73f99aae07a5c91df6f55793c22d685'
BANDS = [(340,.013),(389,.022),(448,.024),(505,.019),(560,.014),(618,.016),(666,.016)]
# Approximate x centers of vertical strokes at band centers, identified
# on the photograph. The second row includes two conflicting strokes.
EXPECTED = [[963,1033],[613,706,776,861,936,1015],[703,871],[896],[],[],[]]
AFTER = [[8,9],[14,15,16,17,18,19],[24,26],[34],[],[],[]]


def runs(redness, y, skew, cut):
    # For each x, count rows in a tilted band with at least one red pixel.
    # Take the best slope. Use a horizontal radius of 2 px, keep peaks
    # supported by >=22 of 43 rows and suppress nearby detections.
    best = np.zeros(1045, dtype=int)
    dy = np.arange(-21,22)
    xs = np.arange(150,1045)
    centers = y + np.rint((xs-590)*skew).astype(int)
    for slope in range(-65,16,5):
        step = np.rint((slope/100)*dy).astype(int)
        v = redness[centers[:,None,None]+dy[None,:,None],
                    xs[:,None,None]+step[None,:,None]+np.arange(-2,3)]
        best[xs] = np.maximum(best[xs], (v.max(2)>cut).sum(1))
    found = []
    for j in np.argsort(-best,kind='stable'):
        if best[j]<22:
            break
        if all(abs(j-t[0])>23 for t in found):
            found.append((int(j),int(best[j])))
    return sorted(found)


def main():
    if len(sys.argv) != 2 or not __debug__:
        sys.exit('Run python3 src/marks.py karban.webp with assertions enabled.')
    source = Path(sys.argv[1])
    assert hashlib.sha256(source.read_bytes()).hexdigest()==SHA, 'Use the specified WebP version'
    pixels = np.asarray(Image.open(source).convert('RGB')).astype(int)
    assert pixels.shape == (970,1200,3)
    r,g,b = pixels.transpose(2,0,1)
    redness = r-g
    for cut in (43,52):
        for i,(y,skew) in enumerate(BANDS):
            found = runs(redness,y,skew,cut)
            print('R-G >',cut, 'row', i+1, found, 'after numeric positions',AFTER[i])
            assert len(found)==len(EXPECTED[i])
            assert all(abs(j-ref)<=9 for (j,h),ref in zip(found,EXPECTED[i]))
    # Separately check short horizontal marks or dark ticks below groups.
    # A missing colored mark is not a classification of a code or a signature.
    for token,x,y in [('186',529,536),('016',842,662),('546',930,658),('475',206,693)]:
        sub = np.s_[y-6:y+7,x-18:x+19]
        print(token, 'red pixels', int((redness[sub]>40).sum()),
              'dark pixels', int((g[sub]<110).sum()))


if __name__ == '__main__':
    main()
