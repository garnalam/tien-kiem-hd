"""Ve canh hoa, buom pixel va rai hoa rung tren nen.   python tools/hoa.py <thu-muc-project>"""
import sys,re,random,math,os
from PIL import Image
G=sys.argv[1]; K=G+'/canh/khong_khi/'; random.seed(11)
hx=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))+(255,)
def imp(p):
    if not os.path.exists(p+'.import'): open(p+'.import','w',newline='\n').write('[remap]\n\nimporter="texture"\ntype="CompressedTexture2D"\n\n[params]\n\ncompress/mode=0\nmipmaps/generate=false\nprocess/fix_alpha_border=true\ndetect_3d/compress_to=0\n')
# 6 khung canh hoa xoay, 8x8;  3 hang mau: hong, trang, la xanh
KH=["........|...33...|..3332..|..33221.|..32211.|...211..|........|........","........|........|..333...|.333322.|.3322211|..22111.|........|........","........|........|........|.33332..|..322211|........|........|........",
"........|........|.11.....|.2221...|.333221.|..33322.|....33..|........","........|...11...|..1222..|..12233.|..22333.|...333..|........|........","........|....1...|...12...|...22...|...23...|...33...|....3...|........"]
PAL=[{'1':'a82c5c','2':'e0588c','3':'ff9cc0'},{'1':'c8a888','2':'f0dcc0','3':'fffaf0'},{'1':'2c7038','2':'58a83c','3':'a4d858'}]
im=Image.new('RGBA',(48,24))
for r,p in enumerate(PAL):
    for f,s in enumerate(KH):
        for y,l in enumerate(s.split('|')):
            for x,c in enumerate(l):
                if c in p: im.putpixel((f*8+x,r*8+y),hx(p[c]))
im.save(K+'canh_hoa.png'); imp(K+'canh_hoa.png')
BM=["11....11|1221.221|12321232|.1234321|..12421.|.1221221|.121.121|..1...1.","...11...|..1221..|..1331..|..1341..|..1241..|..1221..|..1211..|...11..."]
im=Image.new('RGBA',(32,8))
for m,p in enumerate(({'1':'3a2a58','2':'5878e8','3':'9ce0ff','4':'20182c'},{'1':'6a3010','2':'f0a030','3':'ffe880','4':'20182c'})):
    for f,s in enumerate(BM):
        for y,l in enumerate(s.split('|')):
            for x,c in enumerate(l[:8]):
                if c in p: im.putpixel((m*16+f*8+x,y),hx(p[c]))
im.save(K+'buom.png'); imp(K+'buom.png')
# hoa rung quanh goc cay
g=Image.open(G+'/canh/nen.png').convert('RGBA'); px=g.load()
for k,x,z in re.findall(r'\[node name="(phong|cay_hoa|hoa_do)_\d+"[^\]]*\]\nposition = Vector3\(([-\d.]+), [-\d.]+, ([-\d.]+)\)',open(G+'/main.tscn',encoding='utf8').read()):
    x,z=float(x),float(z); n,R,p=dict(phong=(420,3.6,PAL[0]),cay_hoa=(320,3.2,PAL[1]),hoa_do=(16,1.5,PAL[0]))[k]
    for _ in range(n):
        a,r=random.random()*2*math.pi,R*abs(random.gauss(0,.5)); X,Y=int((x+.5+math.cos(a)*r+30)*24),int((z+math.sin(a)*r*.9+28)*24)
        for dx,dy,c in random.choice([((0,0,'3'),(1,0,'2')),((0,0,'3'),(0,1,'2')),((0,0,'2'),(1,0,'3'),(1,1,'1')),((0,0,'3'),(1,0,'3'),(0,1,'2'),(1,1,'1'))]):
            if 0<=X+dx<g.width and 0<=Y+dy<g.height: px[X+dx,Y+dy]=hx(p[c])
g.save(K+'nen_hoa.png'); imp(K+'nen_hoa.png')
