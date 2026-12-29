import os, struct, zlib, math
W=H=1024
px=bytearray(W*H*3)
def C(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))
def setp(x,y,c):
    x=int(x);y=int(y)
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3;px[i:i+3]=bytes(c)
def rect(x0,y0,x1,y1,c):
    for y in range(max(0,int(y0)),min(H,int(y1))):
        for x in range(max(0,int(x0)),min(W,int(x1))): setp(x,y,c)
def ell(cx,cy,rx,ry,c):
    for y in range(int(cy-ry),int(cy+ry)+1):
        for x in range(int(cx-rx),int(cx+rx)+1):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1: setp(x,y,c)
def rrect(x0,y0,x1,y1,r,c):
    rect(x0+r,y0,x1-r,y1,c);rect(x0,y0+r,x1,y1-r,c)
    for cx,cy in [(x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)]: ell(cx,cy,r,r,c)
def poly(pts,c):
    ys=[p[1] for p in pts]
    for y in range(int(min(ys)),int(max(ys))+1):
        xs=[]
        for i in range(len(pts)):
            x1,y1=pts[i];x2,y2=pts[(i+1)%len(pts)]
            if (y1<=y<y2) or (y2<=y<y1): xs.append(x1+(y-y1)*(x2-x1)/(y2-y1))
        xs.sort()
        for i in range(0,len(xs)-1,2): rect(xs[i],y,xs[i+1]+1,y+1,c)
def line(x1,y1,x2,y2,w,c):
    n=max(2,int(math.hypot(x2-x1,y2-y1)*2))
    for i in range(n+1):
        t=i/n;ell(x1+(x2-x1)*t,y1+(y2-y1)*t,w/2,w/2,c)
def outline_ell(cx,cy,rx,ry,w,c):
    for a in range(720):
        t=a*math.pi/360;ell(cx+rx*math.cos(t),cy+ry*math.sin(t),w/2,w/2,c)

INK=C('17202b');CREAM=C('f6d98b');WALL=C('f3c969');FLOOR=C('8c4a2f');RUG=C('c93b3b')
TEAL=C('0f766e');TEAL2=C('14a08f');TEAL3=C('0a4f4a');ORANGE=C('f59e0b');OR2=C('d97706')
WHITE=C('fff7e6');PINK=C('f9a8d4');LIGHT=C('fde68a')

# room
rect(0,0,W,700,WALL);rect(0,700,W,H,FLOOR)
for x in range(0,W,128): line(x,700,x-70,H,5,C('6b341f'))
ell(512,905,470,105,RUG);ell(512,905,400,78,C('e05252'));ell(512,905,300,52,C('f2b04a'))
# picture frame abstract, no text
rrect(690,70,950,285,18,INK);rrect(712,92,928,263,12,C('bae6fd'));ell(820,150,48,48,LIGHT);poly([(712,263),(800,160),(875,263)],C('2f855a'));poly([(800,263),(885,175),(928,263)],C('276749'))
# window light stripes
for i in range(4): poly([(70+i*55,0),(120+i*55,0),(40+i*55,430),(0+i*55,430)],C('f8dc8f'))

# sofa big center right
ell(610,790,390,55,C('5b2d1a'))
rrect(300,330,955,650,55,TEAL3)      # back shadow
rrect(318,300,940,625,55,TEAL)
rrect(345,330,585,560,38,TEAL2);rrect(610,330,850,560,38,TEAL2)
rrect(300,500,960,745,48,TEAL)
rrect(330,545,600,690,35,C('17b3a0'));rrect(625,545,900,690,35,C('17b3a0'))
rrect(275,455,390,760,48,TEAL3);rrect(865,455,975,760,48,TEAL3)
rrect(292,440,390,610,42,TEAL2);rrect(862,440,958,610,42,TEAL2)
rect(360,735,395,810,INK);rect(855,735,890,810,INK)
# seams
line(600,340,600,545,7,TEAL3);line(610,555,610,685,7,TEAL3)
for cx in (465,730):
    ell(cx,445,13,13,TEAL3)
# cat shaped dent on right seat cushion (dark indentation)
ell(760,625,105,42,C('0b6b62'))
ell(760,600,58,48,C('0b6b62'))
poly([(718,575),(730,520),(758,560)],C('0b6b62'));poly([(802,575),(790,520),(762,560)],C('0b6b62'))
outline_ell(760,625,105,42,6,C('064e4a'))
# claw scratches on left armrest, pale torn lines
for i,dx in enumerate(range(0,62,20)):
    line(880+dx,470,905+dx,590,10,WHITE)
    line(880+dx,470,905+dx,590,4,C('fbbf24'))
for i,dx in enumerate(range(0,90,28)):
    line(430+dx,690,455+dx,735,8,WHITE)
# stuffing puffs
for cx,cy,r in [(895,605,24),(930,625,20),(870,640,18)]:
    ell(cx,cy,r,r,WHITE);outline_ell(cx,cy,r,r,4,C('d6c7a8'))
# orange fur tufts on sofa
for cx,cy in [(520,585),(655,650),(835,590),(430,660),(705,420)]:
    for dx,dy in [(-28,8),(-8,-4),(14,4),(30,14)]:
        line(cx+dx,cy+dy,cx+dx+38,cy+dy-12,5,ORANGE)
# toppled cushion on floor front right
poly([(650,800),(860,760),(915,880),(705,930)],C('f59e0b'))
poly([(675,815),(845,782),(885,865),(720,905)],C('fbbf24'))
for i in range(3): line(720+i*42,815,765+i*42,895,8,WHITE)
ell(790,845,16,16,OR2)

# CAT big left foreground, sitting innocent
ell(205,880,180,42,C('5b2d1a'))
# tail curling around, tip near sofa scratches
for a in range(0,150):
    t=math.radians(200-a*1.4);ell(205+165*math.cos(t),790+95*math.sin(t),30,30,OR2)
for a in range(0,150):
    t=math.radians(200-a*1.4);ell(205+165*math.cos(t),790+95*math.sin(t),20,20,ORANGE)
# body
ell(205,705,150,190,ORANGE);ell(205,745,95,135,WHITE)
# stripes body
for y in (600,650,700):
    line(95,y,150,y+18,13,OR2);line(315,y,260,y+18,13,OR2)
# legs and paws, one paw raised innocently
ell(105,860,72,38,ORANGE);ell(305,860,72,38,ORANGE)
ell(105,855,58,30,WHITE);ell(305,855,58,30,WHITE)
for dx in (-28,0,28):
    line(105+dx,838,105+dx,868,5,INK);line(305+dx,838,305+dx,868,5,INK)
line(320,650,405,545,52,ORANGE);ell(415,530,42,42,WHITE)
for dx in (-20,0,20): line(415+dx,500,415+dx,535,5,PINK)
# head huge
poly([(92,360),(118,205),(205,315)],ORANGE);poly([(318,360),(292,205),(205,315)],ORANGE)
poly([(112,330),(128,245),(180,315)],PINK);poly([(298,330),(282,245),(230,315)],PINK)
ell(205,430,165,145,ORANGE)
ell(205,500,105,72,WHITE)
# forehead stripes
for dx in (-55,0,55): line(205+dx,300,205+dx,355,13,OR2)
# innocent huge eyes looking up at viewer
for cx in (140,270):
    ell(cx,425,43,52,WHITE);ell(cx,432,27,36,INK);ell(cx-10,415,11,14,WHITE);ell(cx+12,452,6,6,WHITE)
    # raised brows
    line(cx-38,360,cx-8,342,8,INK);line(cx-8,342,cx+38,358,8,INK)
# nose mouth whiskers
poly([(188,485),(222,485),(205,505)],C('e11d63'))
ell(205,528,13,16,INK);ell(205,528,7,10,C('7f1d3a'))
for s in (-1,1):
    for dy in (-18,0,18): line(205+s*70,500+dy,205+s*175,485+dy*2,5,INK)
# blush
ell(95,500,28,16,PINK);ell(315,500,28,16,PINK)
outline_ell(205,185,88,24,11,C('facc15'))
# stray fur on cat paw / sofa edge
for cx,cy in [(405,505),(430,560)]:
    line(cx,cy,cx+25,cy-22,6,TEAL2)

def chunk(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
raw=b''.join(b'\x00'+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b'')
out='/output/entry.png' if os.path.isdir('/output') else './entry.png'
open(out,'wb').write(png)
print(out,len(png))
