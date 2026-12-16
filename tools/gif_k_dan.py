import sys,glob; sys.path.insert(0,'tools')
from PIL import Image,ImageDraw,ImageFont
from don_ghep import chan
F=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',18); DT=.03; HU=('east','south','north'); D='gen_ai/ket_qua/tho/thien_am/'
doc=lambda p:[Image.open(q).convert('RGBA') for q in sorted(glob.glob(p))]
to=lambda L:[a.resize((a.width*2,a.height*2),0) for a in L]
NG,TA,NO,TI=[to(doc(D+k+'/*.png')) for k in ('dan_ngan','dan_tan','no_tron','tia_tan')]; NG=NG[:16]; TA=TA[:14]; NO=NO[:12]; TI=TI[:11]
TR=15; G=[.06,.05,.05]+[.045]*12+[.07,.08,.09,.1,.09,.08,.08,.08]; TT=.12+sum(G[:TR])          # lúc vung tay
CW=(820,480,480); H=820; NV=((170,560),(240,230),(240,690)); DICH=((5.6,0),(0,6.6),(0,-5.6)); CAOS=(205,112,205); SA=29.7      # đánh xuống: đàn treo thấp, nằm hẳn trước mặt (chien_dau/thien_am.gd)
# tia dây khi đang gảy: (giờ, x m, z m) và chùm cuối
GAY=[(.36,-.9,.3),(.42,.8,-.5),(.47,.1,.8),(.52,-1.5,-.4),(.57,1.4,.4),(.61,-.4,-.9),(.65,.5,.2),(.69,-1.1,.7)]
CUOI=[(TT+.03+i*.012,x,z) for i,(x,z) in enumerate(((0,0),(-.8,-.5),(.8,.45),(-1.5,.2),(1.5,-.3),(-.4,.7),(.45,-.8),(-2,-.2),(2,.3)))]
# python tools/gif_k_dan.py <khung soi> [nam|nu|canh]   (canh: nam và nữ, hướng ngang)
KIEU=(sys.argv+['nam'])[2]; DN={'nam':('tho_dan_nam','k_thien_am'),'nu':('tho_dan_nu','k_ty_ba')}
BO=[('nam',0),('nu',0)] if KIEU=='canh' else [(KIEU,i) for i in range(3)]; TEN={'nam':'dan_nam_K','nu':'dan_nu_K','canh':'dan_nu_K_canh_nam'}[KIEU]
CW=[CW[i] for _,i in BO]; Q=[]
for nn,i in BO:
    f=doc('gen_ai/don_moi/%s/%s/sach/%s/*.png'%(*DN[nn],HU[i])); Q.append((f,chan(f[0])))
def dat(W,im,x,y,w0,w1):
    z=Image.new('RGBA',W.size); z.paste(im,(round(x),round(y))); W.alpha_composite(z)
A=[]; N=int(2.25/DT)
for k in range(N):
    t=k*DT; W=Image.new('RGBA',(sum(CW),H),(64,78,60,255)); ox=0
    for o_,(f,c) in enumerate(Q):
        nn,i=BO[o_]; P=Image.new('RGBA',(CW[o_],H)); X,Y=NV[i]; gx,gy=X+DICH[i][0]*48,Y+DICH[i][1]*SA; CAO=CAOS[i]
        s=.12; cur=0
        for j,x in enumerate(G):
            if t>=s: cur=j
            s+=x
        if t>=s: cur=0
        def nguoi(): dat(P,to([f[cur]])[0],X-c[0]*2,Y-c[1]*2,0,0)
        if i==2: pass
        n=int((t-TT-.07)*17)
        if t>=TT+.07 and n<len(NO): dat(P,NO[n],gx-208,gy-105*2+8,0,0)
        if i==0: nguoi()
        for t0,x,z in sorted(GAY+CUOI,key=lambda v:v[2]):
            u=t-t0
            if u<0: continue
            px,py=gx+x*48,gy+z*SA; tren=round(gy-CAO+(px-gx)*.4-(py-139*2))      # hàng trên cùng còn thấy (nối vào thân đàn trời)
            if u<.06: im=TI[0].copy(); im.paste((0,0,0,0),(0,round(280*(.45 if u<.03 else .8)),128,320))
            else:
                e=int((u-.06)*22)
                if e>=len(TI): continue
                im=TI[e].copy()
            if tren>0: im.paste((0,0,0,0),(0,0,128,min(tren,320)))
            dat(P,im,px-64,py-139*2,0,0)
        if t>=.1:
            a=13-int((t-.1)*(65 if i==1 else 34)); e=int((t-TT-.4)*18)
            im=TA[a] if a>0 else NG[int((t-.1)*26)%16] if e<0 else TA[e] if e<14 else None
            con=(1-min(1,(t-.1)/.42))**3 if i==1 else 0      # đánh xuống: đàn bay từ người ra trước
            if im: dat(P,im,gx-208,gy-CAO-128-(gy-Y-.6*SA)*con,0,0)
        if i: nguoi()
        W.alpha_composite(P,(ox,0)); ImageDraw.Draw(W).text((ox+12,8),'Đàn '+{'nam':'nam','nu':'nữ'}[nn]+' K, '+('ngang','xuống','lên')[i],font=F,fill='white'); ox+=CW[o_]
    A.append(W.convert('RGB'))
P=[a.quantize(240,dither=0) for a in A]
for e,ms in (('',30),('_cham',90)): P[0].save(f'gen_ai/tong_hop/{TEN}{e}.gif',save_all=True,append_images=P[1:],duration=ms,loop=0)
I=[int(x) for x in sys.argv[1].split(',')]; h=round(1000*H/sum(CW)); V=Image.new('RGB',(2000,(len(I)+1)//2*h)); [V.paste(A[min(a,N-1)].resize((1000,h)),(j%2*1000,j//2*h)) for j,a in enumerate(I)]; V.save('C:/Users/itadori-tran/AppData/Local/Temp/claude/s/sk/a.png'); print(N,'hit',TT,TT/DT)
