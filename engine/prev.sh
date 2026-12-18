#!/bin/bash
# prev.sh vNN : preview frames + contact sheet -> $SHORTS_OUT/sheet_vNN_*.jpg
cd "$(dirname "$0")"; rm -f $SHORTS_OUT/prev_$1_*.jpg
python3 make.py $1 --timeline | tail -40; TS=$(python3 make.py $1 --timeline | python3 -c "
import sys,re
o=[]
for l in sys.stdin:
    m=re.match(r'\s*\d+\s+([\d.]+)\s+([\d.]+)\s',l)
    if m: a,b=float(m[1]),float(m[2]); o+=['%.2f'%(a+b*.33),'%.2f'%(a+b*.9)]
print(','.join(o))")
python3 make.py $1 --preview $TS 2>&1 | tail -4
python3 - $1 <<'P'
import sys,glob,os,re
from PIL import Image
o=os.environ['SHORTS_OUT'];v=sys.argv[1]
f=sorted(glob.glob(f'{o}/prev_{v}_*.jpg'),key=lambda p:float(re.search(r'_([\d.]+)\.jpg$',p).group(1)))
for k in range(0,len(f),15):
    g=f[k:k+15];s=Image.new('RGB',(5*324,((len(g)+4)//5)*576))
    for i,p in enumerate(g): s.paste(Image.open(p).convert('RGB').resize((324,576)),((i%5)*324,(i//5)*576))
    s.save(f'{o}/sheet_{v}_{k//15}.jpg',quality=88)
print(len(f),'frames')
P
