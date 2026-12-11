"""Gom tai nguyen cua 5 game ve mot kho chuan: kho/
   python tools/gom_kho.py   (o thu muc project tien-kiem-hd)
Chuan hoa:
 - Moi nhan vat/quai/hieu ung: 1 file PNG ghep cac animation, moi animation mot hang, o vuong bang nhau,
   kem file .json: kich thuoc o, diem goc (chan/tam), so khung, thoi gian tung khung. Pixel giu nguyen 1:1.
 - Ban do: anh toan canh PNG. Giao dien, chan dung, nhac: chep sang, bo byte rac dau file.
 - Hệ ngũ hành: lay tu du lieu goc khi co, khong co thi doan theo mau (ghi ro 'doan')."""
import os,sys,io,json,glob,math,shutil,colorsys
ARGS=sys.argv[1:]
GP=os.path.abspath('games-project'); KHO=os.path.abspath('kho')
os.chdir(GP)
src=open('tools/xem_hinh.py',encoding='utf8').read().split("if __name__")[0]
g_=dict(__name__='kho'); sys.argv=['x','.']; exec(src,g_)
Image=g_['Image']
def draw(parts,pad=2):         # giu vi tri goc: anh + toa do goc tren trai
    parts=[q for q in parts if q[0].width and q[0].height]
    if not parts: return None
    x0=min(q[1] for q in parts);y0=min(q[2] for q in parts);x1=max(q[1]+q[0].width for q in parts);y1=max(q[2]+q[0].height for q in parts)
    if x1-x0>700 or y1-y0>700: return None
    c=Image.new('RGBA',(x1-x0,y1-y0))
    for q in parts: c.alpha_composite(q[0],(q[1]-x0,q[2]-y0))
    b=c.getbbox()
    if not b: return None
    c=c.crop(b); c.ox=x0+b[0]; c.oy=y0+b[1]; return c
g_['draw']=draw
Eng,TK=g_['Eng'],g_['TK']
HE=['kim','moc','thuy','hoa','tho']

def doan_he(ims):
    """doan he theo mau: chi dung cho goi y"""
    w=[0.]*6
    for im in ims[:12]:
        if im is None: continue
        s=im.copy(); s.thumbnail((48,48))
        for r,g,b,a in s.getdata():
            if a<128: continue
            h,l,sa=colorsys.rgb_to_hls(r/255,g/255,b/255); h*=360
            if sa<.18: w[0]+= .6*l; continue           # trang bac -> kim
            if h<22 or h>335: w[3]+=sa
            elif h<48: w[4 if l<.55 else 0]+=sa         # nau -> tho, vang sang -> kim
            elif h<72: w[0]+=sa
            elif h<165: w[1]+=sa
            elif h<255: w[2]+=sa
            else: w[5]+=sa*.7                          # tim: khong he
    i=max(range(6),key=lambda k:w[k]); tong=sum(w) or 1
    return (HE[i] if i<5 else None), round(w[i]/tong,2)

def luu_bo(ten,frames,anims,thu_muc,meo):
    """frames: list anh (co .ox .oy); anims: list [(khung,giay)]. -> json meta"""
    if not anims: anims=[[(i,.1) for i in range(len(frames)) if frames[i] is not None]]
    hang=[]
    for an in anims:
        an=[(f,d) for f,d in an if 0<=f<len(frames) and frames[f] is not None]
        if an: hang.append(an)
    if not hang: return None
    # cung mot o cho ca bo de doi animation khong nhay
    xs=[frames[f].ox for an in hang for f,_ in an]; ys=[frames[f].oy for an in hang for f,_ in an]
    x1=[frames[f].ox+frames[f].width for an in hang for f,_ in an]; y1=[frames[f].oy+frames[f].height for an in hang for f,_ in an]
    x0,y0,X1,Y1=min(xs),min(ys),max(x1),max(y1); W=(X1-x0+1)//2*2; H=(Y1-y0+1)//2*2
    if W*max(len(a) for a in hang)>8192 or W>600 or H>600: return None
    sheet=Image.new('RGBA',(W*max(len(a) for a in hang),H*len(hang)))
    for j,an in enumerate(hang):
        for i,(f,_) in enumerate(an):
            im=frames[f]; sheet.alpha_composite(im,(i*W+im.ox-x0,j*H+im.oy-y0))
    os.makedirs(thu_muc,exist_ok=True); sheet.save(f'{thu_muc}/{ten}.png',optimize=True)
    he,chac=doan_he([frames[f] for an in hang[:3] for f,_ in an[:4]])
    m=dict(ten=ten,anh=os.path.relpath(f'{thu_muc}/{ten}.png',KHO).replace(os.sep,'/'),o=[W,H],goc=[-x0,-y0],
           anim=[dict(khung=len(a),giay=[round(d,3) for _,d in a]) for a in hang],he_doan=he,do_chac=chac,**meo)
    json.dump(m,open(f'{thu_muc}/{ten}.json','w',encoding='utf8'),ensure_ascii=False)
    return m

DM=[]
def gom_eng():
    for mod,kinds in (('thien-tinh-su',[('actor','nhan_vat'),('npc','npc')]),('xxlyz1',[('battle','quai'),('npc','npc')]),
                      ('xxlyz2',[('battle','quai'),('npc','npc')]),('xxlyz3',[('battle','quai'),('battle/magic','hieu_ung'),('npc','npc')])):
        e=Eng(mod)
        for kind,loai in kinds:
            try: c=e.chars(kind)
            except Exception as x: print('loi',mod,kind,x); continue
            n=0
            for k,(fr,an) in sorted(c.items()):
                seqs=[[(q[0],(q[1] if len(q)>1 else 1)*.07) for q in s] for s in an if len(s)>0]
                m=luu_bo(f'{mod}_{kind.replace("/","-")}_{k}',fr,seqs,f'{KHO}/hinh/{loai}',dict(game=mod,loai=loai,nguon=f'{kind}/{k}'))
                if m: DM.append(m); n+=1
            print(mod,kind,'->',loai,n)
def gom_tk():
    t=TK(); seen=set(); n=0
    for f in sorted(glob.glob(t.r+'*.dbs')):
        tb=int(os.path.basename(f)[:-4],16)>>24
        for i in range(400):
            try: a,b=t.cell(tb<<24|i,0),t.cell(tb<<24|i,1)
            except Exception: break
            if b>>24!=1 or a>>24!=2 or (a,b) in seen: continue
            try: o=t.load('%x'%b,'%x'%a)
            except Exception: continue
            seen.add((a,b))
            fr=[draw(t.frame(o,k)) if len(o['fr'][k])<80 else None for k in range(len(o['fr']))]
            seqs=[[(x,.07) for x in ac] for ac in o['act'] if ac]
            loai='tk_%02x'%tb
            m=luu_bo(f'tkvt_{tb:02x}_{i:03d}',fr,seqs,f'{KHO}/hinh/{loai}',dict(game='tien-kiem-van-tam',loai=loai,nguon=f'{tb:x}:{i}'))
            if m: DM.append(m); n+=1
    print('tkvt',n)
def chep_tho():
    """giao dien, chan dung, nhac, ban do"""
    for mod in ('thien-tinh-su','xxlyz1','xxlyz2','xxlyz3'):
        r=f'{mod}/src/main/resources/'
        for sub,dich in (('data/ui','giao_dien'),('data/head','chan_dung'),('data/cover','giao_dien'),('xiaotubiao','giao_dien'),('data/sword','hieu_ung_le')):
            for p in glob.glob(r+sub+'/*.png'):
                im=g_['png'](p); os.makedirs(f'{KHO}/{dich}/{mod}',exist_ok=True); im.save(f'{KHO}/{dich}/{mod}/{sub.split("/")[-1]}_{os.path.basename(p)}')
        for p in glob.glob(r+'data/music/*')+glob.glob(r+'*.mid'):
            os.makedirs(f'{KHO}/am_nhac/{mod}',exist_ok=True); shutil.copy(p,f'{KHO}/am_nhac/{mod}/'+os.path.basename(p))
    r='tien-kiem-van-tam/src/main/resources/'
    for p in glob.glob(r+'*.mid'):
        os.makedirs(f'{KHO}/am_nhac/tien-kiem-van-tam',exist_ok=True); shutil.copy(p,f'{KHO}/am_nhac/tien-kiem-van-tam/')
    for p in glob.glob(GP+'/hinh/*'):
        os.makedirs(f'{KHO}/ban_do_xem_truoc',exist_ok=True); shutil.copy(p,f'{KHO}/ban_do_xem_truoc/')
def ban_do():
    n=0
    for mod in ('thien-tinh-su','xxlyz1','xxlyz2','xxlyz3'):
        e=Eng(mod); os.makedirs(f'{KHO}/ban_do/{mod}',exist_ok=True)
        for f in glob.glob(e.r+'data/map/*.mid'):
            k=int(os.path.basename(f)[:-4])
            try:
                im=e.map(k)
                if im: im.convert('RGB').save(f'{KHO}/ban_do/{mod}/{k:03d}.png'); n+=1
            except Exception: pass
    t=TK(); os.makedirs(f'{KHO}/ban_do/tien-kiem-van-tam',exist_ok=True)
    for f in sorted(glob.glob(t.r+'*.cmpx')):
        try: t.map(f).convert('RGB').save(f'{KHO}/ban_do/tien-kiem-van-tam/{os.path.basename(f)[:-5]}.png'); n+=1
        except Exception: pass
    print('ban do',n)
if __name__=='__main__':
    lam=ARGS or ['hinh','tho','ban_do']
    if 'hinh' in lam:
        shutil.rmtree(KHO+'/hinh',ignore_errors=True); gom_eng(); gom_tk()
        json.dump(DM,open(KHO+'/hinh.json','w',encoding='utf8'),ensure_ascii=False)
    if 'tho' in lam: chep_tho()
    if 'ban_do' in lam: ban_do()
