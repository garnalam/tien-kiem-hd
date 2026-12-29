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
def vet(o,p0,p1,mo=1.,day=.6):      # vet cat lua tieu bay de lai tu p0 toi p1 (dau sang o p1)
    a=im('vet_bay_0'); a=a.crop(a.getbbox()); L=math.dist(p0,p1); a=a.resize((int(L),max(4,int(a.height*day))),0)
    a=bien(a,1,0,math.degrees(math.atan2(-(p1[1]-p0[1]),p1[0]-p0[0])),mo); o.g(a,(p0[0]+p1[0])/2,(p0[1]+p1[1])/2)
def ngz(o,t,x,y=DAT,lat=0,z=1.,mo=1.):
    if y>=DAT-4: o.bong(x)
    a=bien(im(t),z,lat,0,mo); b=a.getbbox(); o.d(a,x-(b[0]+b[2])/2,y-b[3]); return x-(b[0]+b[2])/2, y-b[3]
E1=[(215,0),(270,1),(325,2)]
def rA():
    L=[]; Y=DAT-40
    o=O(); [o.q(x,l,2 if i==1 else 0,i==1) for i,(x,l) in enumerate(E1)]; o.ng('b_nem_0',75); vet(o,(130,Y),(385,Y)); fx(o,'trung_cat_0',270,Y,.6); o.tieu(392,Y,3,1.35,1); L.append((o,'1. ném xuyên bầy, vệt cát lửa cắt qua'))
    o=O(); ngz(o,'e_chay_0',255,DAT-48,0,.8); [o.q(x,l,k,True) for x,l,k in ((215,0,3),(270,1,4),(325,2,2))]; vet(o,(150,Y),(405,Y),.45); o.tieu(410,Y-8,6,1.35,1); L.append((o,'2. chạy vòng ra sau bầy, đuổi theo tiêu'))
    o=O(); [o.q(x,l,k,True) for x,l,k in ((215,0,3),(270,1,3),(325,2,2))]; vet(o,(130,Y),(370,Y),.3); v=o.ng('e_bat_0',385,DAT-34,1); o.tieu(v[0]+22,v[1]+30,2,1.35,1); L.append((o,'3. bật lên bắt tiêu ở phía bên kia'))
    o=O(); [o.q(x,l,k,True) for x,l,k in ((215,0,4),(270,1,2),(325,2,3))]; vet(o,(130,Y),(370,Y),.25); vet(o,(345,DAT-70),(45,DAT-25)); fx(o,'trung_cat_0',215,DAT-40,.55,lat=1); o.ng('g_vut_1',385,DAT,1); o.tieu(40,DAT-25,5,1.35,1); L.append((o,'4. ném ngược lại; rồi ném tiếp từ trên, từ dưới'))
    o=O(); [vet(o,p,q,.8,.5) for p,q in (((120,Y),(400,Y)),((380,DAT-80),(70,DAT-15)),((150,DAT-100),(360,DAT+10)),((330,DAT-115),(170,DAT+15)))]; [o.q(x,l,9,True) for x,l in E1]; v=o.ng('k_truot_1',95); o.tieu(v[0]+55,v[1]+8,4,1.35,1); L.append((o,'5. bốn vệt cắt chéo qua bầy, trượt gối bắt tiêu'))
    return L
def rB():
    L=[]; E=[(240,0),(310,1),(375,2)]
    o=O(); [o.q(x,l,0) for x,l in E]; v=o.ng('a_thap_0',120); phang(o,v[0]+12,DAT-4,0,1); fx(o,'toe_cat_0',v[0]-20,DAT-25,.4,lat=1,mo=.8); L.append((o,'1. hạ thấp, miết tiêu xuống cát cho nóng trắng'))
    o=O(); [o.q(x,l,1) for x,l in E]; fx(o,'ranh_chay_0',85,DAT-4,.45,mo=.7); v=o.ng('e_chay_0',150); o.tieu(v[0]+15,v[1]+45,2,1.35,1); L.append((o,'2. chạy đà ba bước'))
    o=O(); [o.q(x,l,1) for x,l in E]; v=o.ng('g_vut_1',95); vet(o,(150,DAT-22),(215,DAT-18)); o.tieu(220,DAT-18,4,1.35,1); L.append((o,'3. ném hết sức một đường thẳng sát đất'))
    o=O(); fx(o,'xe_cat_0',270,DAT-12,1.0,goc=-21); o.q(235,0,4,True,DAT-38,goc=25); o.q(300,1,3,True,DAT+20,goc=-20); o.q(372,2,4,True,DAT-40,1,goc=-25); o.tieu(415,DAT-14,6,1.35,1); ngz(o,'e_dung_0',60,DAT,0,.9); L.append((o,'4. tiêu xẻ đôi cát như rẽ nước, quái văng hai bên'))
    o=O(); fx(o,'xe_cat_0',255,DAT-10,1.0,goc=-21,mo=.45); [o.q(x,l,9,True,y) for (x,l),y in zip(E,(DAT-30,DAT+18,DAT-34))]; fx(o,'toe_cat_0',250,DAT-20,.55,mo=.5); o.ng('g_lui_1',345); o.tieu(392,DAT-10,1,1.35,1); L.append((o,'5. cát đổ vùi bầy, cô lộn người rút tiêu'))
    return L
def rC():
    L=[]; E=[(255,0),(320,1),(390,2)]
    o=O(); [o.q(x,l,0) for x,l in E]; fx(o,'duoi_cat_0',300,DAT-70,.7,lat=1,goc=-15); v=ngz(o,'k_sau_1',110,DAT,0,.76); o.tieu(380,DAT-95,3,1.35,1); L.append((o,'1. quay lưng hất tiêu qua vai, tiêu bay vòng ra sau'))
    o=O(); o.q(255,0,3,True); o.q(320,1,2,True); o.q(390,2,0); v=o.ng('b_da_0',120); vet(o,(150,DAT-55),(285,DAT-185)); o.tieu(292,DAT-192,5,1.35,1); L.append((o,'2. hất gót đá tiêu vọt lên cao'))
    o=O(); o.q(255,0,4,True); o.q(320,1,2,True); o.q(390,2,6,True); vet(o,(330,DAT-200),(385,DAT-50)); fx(o,'trung_cat_0',390,DAT-40,.6); o.tieu(388,DAT-45,7,1.35,1); o.ng('k_lon_0',150); L.append((o,'3. tiêu rơi trúng con xa, cô nhào lộn một tay'))
    o=O(); [o.q(x,l,k,True) for x,l,k in ((255,0,6),(320,1,7),(390,2,8))]; v=o.ng('k_lon_1',120); vet(o,(165,DAT-14),(415,DAT-12)); [fx(o,'trung_cat_0',x,DAT-14,.4) for x in (255,320,390)]; o.tieu(418,DAT-12,2,1.35,1); L.append((o,'4. từ thế lộn ngược ném sát đất cắt chân cả hàng'))
    o=O(); [o.q(x,l,9,True) for x,l in E]; v=o.ng('h_lac_1',120); tay(o,v,(97,-24),1,1); L.append((o,'5. tiêu bay về, cô đón trên đầu ngón tay'))
    return L
HANG=[('A. Tứ Phương Tiếp Tiêu (chạy khắp nơi, tiêu cắt từ bốn phía)','Cô ném tiêu xuyên bầy rồi tự chạy vòng sang bên kia bắt lấy, ném ngược lại; cứ thế bốn lần từ bốn phía. Mỗi đường tiêu bay để lại một vệt cát lửa, bốn vệt cắt chéo nhau trên bầy.','Đã soát: chưa ai chạy vòng bắt rồi ném lại từ bốn phía. Khác đòn J (tiêu tự quay về): ở đây cô chạy tới bắt. Hơi giống phi tiêu nam chiêu 1 (lao giữa bầy, rãnh lửa), nhưng vệt cắt là của tiêu bay.  Đấu 1 người: mỗi lần chỉ một đường, đối thủ phải xoay theo cô.',rA),
 ('B. Xẻ Sa Mạc (một phát ném cực mạnh)','Cô miết tiêu xuống cát cho nóng trắng, chạy đà rồi ném một đường thẳng sát đất. Tiêu xẻ đôi mặt cát như rẽ nước, quái văng sang hai bên rồi bị cát đổ vùi. Cô chạy dọc rãnh, lộn người rút tiêu.','Đã soát: chưa ai rẽ cát. Hai vệt cát là rãnh thấp hai bên, không phải cọc mọc lên, không phải ngọn cồn như bản đã bỏ. Tiêu bay thẳng, cô không lao xuyên địch.  Đấu 1 người: lúc miết tiêu là báo trước, bước ngang là né được.',rB),
 ('C. Tam Kỳ Thủ (ba phát ném lạ mắt)','Ba cú ném làm trò của người trong đoàn buôn: quay lưng hất qua vai cho tiêu bay vòng ra sau bầy; hất gót đá tiêu vọt lên rơi trúng con xa; nhào lộn một tay ném sát đất cắt chân cả hàng. Tiêu về, cô đón trên đầu ngón tay.','Đã soát: chưa ai ném kiểu này. Cú hất gót hơi giống quạt nam chiêu 4 (tâng quả gió), ở đây chỉ một cú. Vệt cong dùng lại hình đuôi cát của bảng cũ.  Đấu 1 người: ba phát từ ba hướng khác nhau, khó đỡ hết.',rC)]
KC=10; RW=5*W+6*KC; RH=H+34+92; TOP=84
V=Image.new('RGB',(RW,TOP+RH*3+10),(24,27,24)); d=ImageDraw.Draw(V)
d.text((KC+4,8),'Phi tiêu nữ (Nhật Sa), chiêu 2: ba hướng mới, phi tiêu là thứ đánh chính',font=f(32,1),fill=(255,236,190))
d.text((KC+4,52),'Phi tiêu dán đúng hình gốc, cùng một cỡ. Dáng người vẽ thử cho bản phác; làm thật sẽ là động tác liền mạch, đủ 3 hướng.',font=f(19),fill=(240,170,150))
for i,(t,m,s,r) in enumerate(HANG):
    y=TOP+i*RH; d.text((KC+4,y),t,font=f(25,1),fill=(255,200,110)); d.text((KC+4,y+34),m,font=f(18),fill=(235,235,225)); d.text((KC+4,y+60),s,font=f(17),fill=(205,215,140))
    for j,(o,c) in enumerate(r()):
        x=KC+j*(W+KC); V.paste(o.v.convert('RGB'),(x,y+88)); d.rectangle((x,y+88+H,x+W-1,y+88+H+27),fill=(38,44,38)); d.text((x+8,y+89+H),c,font=f(16),fill='white')
V.save('gen_ai/tong_hop/tieu_nu_chieu2b_phac.png'); print(V.size)
