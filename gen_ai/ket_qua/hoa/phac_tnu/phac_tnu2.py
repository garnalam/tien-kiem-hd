import sys; S_=sys.argv[1]; sys.argv=sys.argv[:1]; sys.path.insert(0,'tools')
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from gif_chieu_dao_nam import quai
R='gen_ai/ket_qua/hoa/phac_tnu/'; W,H=430,320; DAT=262; NEN=(64,80,60)
f=lambda z,b=0: ImageFont.truetype('C:/Windows/Fonts/segoeui%s.ttf'%('b' if b else ''),z)
tr=Image.open('chien_dau/tieu4_tran.png').convert('RGBA'); xo=Image.open('chien_dau/tieu4_xoay.png').convert('RGBA')
def im(t): return Image.open(R+t+'.png').convert('RGBA')
def bien(a,z=1,lat=0,goc=0,mo=1.):
    if lat: a=a.transpose(0)
    if z!=1: a=a.resize((max(1,int(a.width*z)),max(1,int(a.height*z))),0)
    if goc: a=a.rotate(goc,0,True)
    if mo<1: a.putalpha(a.getchannel('A').point(lambda v:int(v*mo)))
    return a
class O:
    def __init__(s): s.v=Image.new('RGBA',(W,H),NEN+(255,))
    def d(s,a,x,y): s.v.alpha_composite(a,(max(0,int(x)),max(0,int(y))),(max(0,-int(x)),max(0,-int(y)))) if x<W and y<H else None
    def g(s,a,x,y): s.d(a,x-a.width/2,y-a.height/2)              # tam
    def c(s,a,x,y=DAT): b=a.getbbox(); s.d(a,x-(b[0]+b[2])/2,y-b[3])      # chan
    def bong(s,x,y=DAT,r=30):
        b=Image.new('RGBA',(W,H)); ImageDraw.Draw(b).ellipse((x-r,y-7,x+r,y+5),fill=(0,0,0,80)); s.v.alpha_composite(b)
    def ng(s,t,x,y=DAT,lat=0,mo=1.): 
        if y>=DAT-4: s.bong(x)
        a=bien(im(t),1,lat,0,mo); b=a.getbbox(); s.d(a,x-(b[0]+b[2])/2,y-b[3]); return x-(b[0]+b[2])/2, y-b[3]
    def tieu(s,x,y,k=0,z=1.5,lua=0): s.g(bien((xo if lua else tr).crop((k*72,0,k*72+72,72)),z),x,y)
    def q(s,x,loai=0,i=0,h=False,y=DAT,lat=0,goc=0): 
        a=bien(quai(LO[loai],i,h),QZ,lat,goc); s.bong(x,y,26); b=a.getbbox(); s.d(a,x-(b[0]+b[2])/2,y-b[3])
LO=[0,1,2]; QZ=1.45
def tay(o,vt,p,k=0,lua=0,z=1.35): o.tieu(vt[0]+p[0],vt[1]+p[1],k,z,lua)
def fx(o,t,x,y,z=1,lat=0,goc=0,mo=1.,chan=0):
    a=bien(im(t),z,lat,goc,mo); (o.c if chan else o.g)(a,x,y)
def sau(o,t,x,k=2):      # deo tieu sau lung
    b=im(t).getbbox(); o.tieu(x-6,DAT-58,k,1.35); return o.ng(t,x)
import math
def phang(o,x,y,k=0,lua=0,z=1.35,sy=.38):      # tieu nam ngang tren cat: chi ep doc cho ra goc nhin nghieng
    a=bien((xo if lua else tr).crop((k*72,0,k*72+72,72)),z); a=a.resize((a.width,int(a.height*sy)),0); o.g(a,x,y)
def duong(o,p0,p1,mo=1.):      # duong lua bao truoc tu p0 toi p1
    a=im('duong_huong_0'); a=a.crop(a.getbbox()); L=math.dist(p0,p1); a=a.resize((int(L),max(3,int(a.height*.45))),0)
    a=bien(a,1,0,math.degrees(math.atan2(-(p1[1]-p0[1]),p1[0]-p0[0])),mo); o.g(a,(p0[0]+p1[0])/2,(p0[1]+p1[1])/2)
def rA():
    L=[]
    o=O(); [o.q(x,l,0) for x,l in ((275,0),(340,1),(402,2))]; v=o.ng('f_buong_0',95); fx(o,'toe_cat_0',205,DAT-22,.45,mo=.6); phang(o,v[0]+170,DAT-4,0,1); L.append((o,'1. đặt phi tiêu nằm xuống cát, tiêu bốc lửa'))
    o=O(); fx(o,'toe_cat_0',105,DAT-40,.85); [o.q(x,l,k) for x,l,k in ((285,0,0),(345,1,1),(405,2,0))]; o.ng('f_luot_1',180,DAT-14); phang(o,180,DAT-8,3,1,sy=.45); L.append((o,'2. nhảy lên tiêu, lướt đi, cát cháy tóe sau'))
    o=O(); fx(o,'song_con_0',175,DAT+4,.95,chan=1); [o.q(x,l,k,True) for x,l,k in ((115,0,3),(195,1,2))]; o.q(400,2,0); o.ng('f_luot_1',318,DAT-14); phang(o,318,DAT-8,5,1,sy=.45); L.append((o,'3. lượn qua bầy, ngọn cồn cát lửa dâng theo'))
    o=O(); [o.q(x,l,k,True) for x,l,k in ((235,0,4),(305,1,3),(380,2,2))]; fx(o,'song_con_0',300,DAT+4,.98,chan=1); phang(o,80,DAT-6,6,1,sy=.45); o.ng('f_lat_1',80,DAT-62); L.append((o,'4. lộn ra sau, ngọn cồn đổ ập lên bầy'))
    o=O(); fx(o,'ranh_chay_0',300,DAT-6,.95); [o.q(x,l,9,True) for x,l in ((235,0),(305,1),(380,2))]; fx(o,'toe_cat_0',300,DAT-30,.7,mo=.45); sau(o,'a_giam_0',95); L.append((o,'5. cát cháy vùi cả bầy, tiêu về lưng'))
    return L
def rB():
    L=[]; E=[(255,0),(325,1),(398,2)]; T3=[(x,DAT-34) for x,_ in E]
    o=O(); fx(o,'la_ban_0',108,DAT-70,.78); [o.q(x,l,0) for x,l in E]; sau(o,'g_ngam_0',100); L.append((o,'1. la bàn vàng hiện sau lưng'))
    o=O(); fx(o,'la_ban_0',90,DAT-78,.62,mo=.85); [o.q(x,l,1) for x,l in E]; v=sau(o,'g_ngam_0',100); h=(v[0]+142,v[1]+53); [duong(o,h,t) for t in T3]; L.append((o,'2. kim lửa chỉ từng con, đường lửa báo trước'))
    o=O(); fx(o,'la_ban_0',90,DAT-78,.5,mo=.5); o.q(255,0,3,True); o.q(325,1,1); o.q(398,2,1); h=(150,DAT-60); duong(o,h,T3[0],.35); [duong(o,h,t,.6) for t in T3[1:]]; o.ng('g_lui_1',85); o.tieu(240,DAT-50,4,1.35,1); L.append((o,'3. lộn ngược tránh đòn, tiêu bay dọc đường thứ nhất'))
    o=O(); o.q(255,0,9,True); o.q(325,1,4,True); o.q(398,2,3,True); v=o.ng('g_vut_1',105); duong(o,(v[0]+143,v[1]+87),T3[2],.5); o.tieu(385,DAT-45,6,1.35,1); L.append((o,'4. ném tiếp đường thứ hai, thứ ba'))
    o=O(); fx(o,'la_ban_0',100,DAT-80,.42,mo=.35); [o.q(x,l,9,True) for x,l in E]; v=o.ng('e_dung_0',100); tay(o,v,(114,30),2); L.append((o,'5. la bàn khép lại, trúng đúng từng con'))
    return L
def rC():
    L=[]; E=[(280,0),(345,1),(405,2)]
    o=O(); [o.q(x,l,0) for x,l in E]; v=o.ng('h_lac_1',120); tay(o,v,(97,-24),1,1); L.append((o,'1. xoay tiêu trên đầu ngón tay'))
    o=O(); fx(o,'mua_xu_0',135,DAT-95,.88,mo=.95); [o.q(x,l,0) for x,l in E]; v=o.ng('h_ran_0',130); tay(o,v,(85,-20),3,1); L.append((o,'2. múa điệu sa mạc, mưa xu vàng nung rơi'))
    o=O(); fx(o,'hao_xu_0',130,DAT-40,.82,chan=1); [o.q(x,l,0) for x,l in E]; v=o.ng('h_xoe_1',130); tay(o,v,(135,28),5,1); L.append((o,'3. xu kết thành vầng hào quang sau lưng'))
    o=O(); fx(o,'hao_xu_0',95,DAT-40,.62,chan=1,mo=.7); o.q(255,0,3,True); o.q(335,1,0); o.q(400,2,0); fx(o,'no_xu_0',255,DAT-45,.7); v=o.ng('b_nem_0',95); o.tieu(300,DAT-60,4,1.35,1); L.append((o,'4. ném: con nào trúng, xu nổ trên con đó'))
    o=O(); fx(o,'hao_xu_0',100,DAT-40,.62,chan=1,mo=.7); [o.q(x,l,9,True) for x,l in ((255,0),(335,1),(405,2))]; [fx(o,'no_xu_0',x,DAT-35,.55) for x in (335,405)]; v=o.ng('e_dung_0',100); tay(o,v,(114,30),2,1); L.append((o,'5. vầng xu còn sau lưng, ném tới đâu nổ tới đó'))
    return L
HANG=[('A. Lướt Cồn (di chuyển, lượn quanh bầy)','Cô đặt phi tiêu nằm xuống cát rồi nhảy lên lướt. Tiêu xoay dưới chân xới cát cháy thành một ngọn cồn khổng lồ cuộn theo sau. Cô lượn qua bầy, lộn ra sau, ngọn cồn đổ ập xuống.','Đã soát: chưa ai lướt trên cát. Hơi giống kiếm nam chiêu 4 (cưỡi kiếm bay) nhưng đây lượn sát đất; ngọn cồn có dáng sóng như trượng nữ chiêu 2, khác chất: cát cháy.  Đấu 1 người: cồn đổ một lần, né được.',rA),
 ('B. La Bàn Thương Đoàn (đánh xa, báo trước rồi ném trúng)','Người dẫn đoàn buôn đọc hướng bằng la bàn. La bàn vàng hiện sau lưng, kim lửa chỉ từng con, mỗi hướng hiện một đường lửa báo trước. Cô nhào lộn, ném dọc từng đường, không trượt phát nào.','Đã soát: chưa ai dùng la bàn. Vòng vàng trên không hơi giống vòng mây giáo nam; cung K có vòng báo chỗ rơi (đây là đường báo hướng).  Đấu 1 người: đường lửa hiện trước nửa giây, nhanh thì né được: nói trước, làm thật.',rB),
 ('C. Kim Tiền Vũ (tăng sức, múa điệu sa mạc)','Cô xoay tiêu trên đầu ngón tay, múa điệu sa mạc. Mưa đồng xu vàng nung rơi xuống, kết thành vầng hào quang sau lưng. Trong vài giây, cô ném trúng con nào thì xu nổ trên con đó.','Đã soát: chưa ai dùng đồng xu (cô là người dẫn đoàn buôn). Cùng vai tăng sức như quạt nữ chiêu 2 và đao nam chiêu 3.  Đấu 1 người: vầng xu ở sau lưng, không che ai; đối thủ thấy là biết cô đang mạnh lên.',rC)]
KC=10; RW=5*W+6*KC; RH=H+34+92; TOP=84
V=Image.new('RGB',(RW,TOP+RH*3+10),(24,27,24)); d=ImageDraw.Draw(V)
d.text((KC+4,8),'Phi tiêu nữ (Nhật Sa), chiêu 2: ba hướng mới thay cho Vai Trái Đấy',font=f(32,1),fill=(255,236,190))
d.text((KC+4,52),'Phi tiêu dán đúng hình gốc. Dáng người vẽ thử cho bản phác; làm thật sẽ là động tác liền mạch, đủ 3 hướng.',font=f(19),fill=(240,170,150))
for i,(t,m,s,r) in enumerate(HANG):
    y=TOP+i*RH; d.text((KC+4,y),t,font=f(25,1),fill=(255,200,110)); d.text((KC+4,y+34),m,font=f(18),fill=(235,235,225)); d.text((KC+4,y+60),s,font=f(17),fill=(205,215,140))
    for j,(o,c) in enumerate(r()):
        x=KC+j*(W+KC); V.paste(o.v.convert('RGB'),(x,y+88)); d.rectangle((x,y+88+H,x+W-1,y+88+H+27),fill=(38,44,38)); d.text((x+8,y+89+H),c,font=f(16),fill='white')
V.save('gen_ai/tong_hop/tieu_nu_chieu2_phac.png'); print(V.size)
