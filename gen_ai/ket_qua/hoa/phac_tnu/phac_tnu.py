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
def tia(o,x,y0,z=.62,goc=0):
    a=im('tia_nang_0'); a=bien(a.crop((0,0,a.width,a.getbbox()[3])),.85); h=min(a.height,DAT+14-y0); a=a.crop((0,a.height-h,a.width,a.height)); o.d(a,x-a.width/2,y0)
def r1():
    L=[]
    o=O(); [o.q(x,l,0) for x,l in ((230,0),(310,1),(385,2))]; v=o.ng('a_xoay_0',85); tay(o,v,(134,66),1,1); L.append((o,'1. xoay người lướt vào giữa bầy'))
    o=O(); fx(o,'ranh_chay_0',120,DAT-4,.75); o.q(232,0,0,True); o.q(320,1,1); o.q(392,2,0); v=o.ng('a_thap_0',150); fx(o,'luu_ly_0',236,DAT-40,.95,1,-20); tay(o,v,(136,108),3,1); L.append((o,'2. tiêu cháy quẹt cát, vệt chém đông thành thủy tinh'))
    o=O(); o.q(120,0,1,True); o.q(210,1,0,True); o.q(385,2,0); fx(o,'luu_ly_0',122,DAT-42,.95,1,-20); fx(o,'luu_ly_0',214,DAT-62,1.1,0,70); v=o.ng('a_nga_1',300); tay(o,v,(126,30),5,1); L.append((o,'3. xoay tiếp, mỗi con một lưỡi thủy tinh'))
    o=O(); o.q(70,0,1,True); o.q(160,1,0,True); o.q(250,2,1,True); fx(o,'luu_ly_0',72,DAT-42,.95,1,-20); fx(o,'luu_ly_0',164,DAT-62,1.1,0,70); fx(o,'luu_ly_0',254,DAT-40,1.0,1,30); sau(o,'a_giam_1',360); L.append((o,'4. dừng lại, giậm gót một cái'))
    o=O(); [o.q(x,l,k,True) for x,l,k in ((70,0,9),(160,1,9),(250,2,9))]; fx(o,'luu_ly_vo_0',165,DAT-70,1.35); sau(o,'a_giam_0',372); L.append((o,'5. thủy tinh vỡ tung, mảnh cắt cả bầy'))
    return L
def r2():
    L=[]
    o=O(); [o.q(x,l,0) for x,l in ((265,0),(335,1),(398,2))]; sau(o,'b_chi_0',85); d=ImageDraw.Draw(o.v); d.rounded_rectangle((60,52,352,92),9,fill=(250,240,215)); d.polygon([(110,91),(128,91),(108,112)],fill=(250,240,215)); d.text((72,60),'Ta ném vào vai trái ngươi đấy!',font=f(18,1),fill=(90,30,20)); L.append((o,'1. chỉ tay báo trước chỗ mình ném'))
    o=O(); [o.q(x,l,1) for x,l in ((265,0),(335,1),(398,2))]; o.ng('b_nem_0',90); o.tieu(330,95,3,1.35,1); L.append((o,'2. ném lướt qua đầu, địch tưởng trượt'))
    o=O(); o.q(215,0,2,True,goc=-14); o.q(335,1,0); o.q(398,2,0); o.ng('b_da_0',140); L.append((o,'3. tay không lao vào đá xoay hai cú'))
    o=O(); fx(o,'duoi_cat_0',318,DAT-84,1.05); o.q(255,0,0,True); o.q(325,1,0,True); o.q(392,2,0,True); o.tieu(236,DAT-112,6,1.35,1); o.ng('b_ngua_1',95); L.append((o,'4. ngả người trượt dưới, tiêu về từ sau lưng địch'))
    o=O(); fx(o,'duoi_cat_0',330,DAT-60,.8,mo=.55); [o.q(x,l,9,True) for x,l in ((235,0),(315,1),(390,2))]; v=o.ng('e_dung_0',100); tay(o,v,(114,30),2); L.append((o,'5. giơ tay bắt lại, trúng đúng vai trái'))
    return L
def r3():
    L=[]
    o=O(); fx(o,'ao_anh_0',215,150,1.0,mo=.28); [o.q(x,l,0) for x,l in ((285,0),(345,1),(400,2))]; v=o.ng('c_khan_0',110); o.tieu(v[0]+90,v[1]+18,1,1.35); L.append((o,'1. múa, hơi nóng bốc lên run rẩy'))
    o=O(); fx(o,'ao_anh_0',215,135,1.3); [o.q(x,l,2,True,lat=1) for x,l in ((250,0),(320,1),(390,2))]; o.ng('c_khan_1',90,mo=.45); L.append((o,'2. thành vàng ảo ảnh hiện ra, địch lóa mắt'))
    o=O(); fx(o,'ao_anh_0',215,135,1.3); [o.q(x,l,3,True) for x,l in ((90,0),(160,1),(230,2))]; o.ng('e_chay_0',365,lat=1); L.append((o,'3. địch đánh vào ảo ảnh, cô ra từ phía sau'))
    o=O(); fx(o,'ao_anh_0',215,135,1.3,mo=.7); [o.q(x,l,0,True) for x,l in ((90,0),(160,1),(230,2))]; o.ng('b_nem_0',355,lat=1); fx(o,'ranh_chay_0',190,DAT-52,.8); o.tieu(75,DAT-52,4,1.35,1); L.append((o,'4. một tiêu xuyên lưng cả hàng'))
    o=O(); fx(o,'bao_cat_0',190,DAT+8,.95,chan=1,mo=.9); [o.q(x,l,9,True) for x,l in ((90,0),(160,1),(230,2))]; v=o.ng('e_dung_0',350,lat=1); o.tieu(v[0]+50,v[1]+30,2,1.35); L.append((o,'5. thành vàng sụp thành cát cháy đổ xuống'))
    return L
def r4():
    L=[]
    o=O(); [o.q(x,l,0) for x,l in ((250,0),(325,1),(395,2))]; v=o.ng('d_tung_0',90); o.tieu(150,95,3,1.35,1); L.append((o,'1. tung tiêu lên trời, cát bay theo'))
    o=O(); [o.q(x,l,0) for x,l in ((250,0),(325,1),(395,2))]; o.ng('c_khan_0',90); fx(o,'thau_kinh_0',235,88,1.05); o.tieu(235,88,5,1.2); L.append((o,'2. cát chảy thành tấm kính lớn hứng nắng'))
    o=O(); o.q(325,1,1); o.q(395,2,1); o.q(235,0,0,True); tia(o,240,70,.72); fx(o,'thau_kinh_0',240,72,.95); o.tieu(240,72,6,1.1); o.ng('d_keo_0',95); L.append((o,'3. kéo tay, nắng dồn thành một cột lửa'))
    o=O(); fx(o,'ranh_chay_0',250,DAT,.85); o.q(215,0,3,True); o.q(290,1,0,True); tia(o,345,70,.72); o.q(405,2,0,True); fx(o,'thau_kinh_0',345,72,.95); o.tieu(345,72,7,1.1); o.ng('d_quet_0',95); L.append((o,'4. vung tay tới đâu, cột nắng quét tới đó'))
    o=O(); fx(o,'ranh_chay_0',300,DAT-12,.95); [o.q(x,l,9,True) for x,l in ((225,0),(300,1),(385,2))]; fx(o,'luu_ly_vo_0',300,95,.95); o.ng('b_da_0',110); o.tieu(215,110,2,1.35,1); L.append((o,'5. đá vỡ kính, mảnh nắng rơi xuống bầy'))
    return L
def r5():
    L=[]
    o=O(); [o.q(x,l,0,lat=a) for x,l,a in ((55,0,1),(120,2,1),(310,1,0),(385,0,0))]; sau(o,'e_quy_0',215); L.append((o,'1. bị vây bốn phía, cô quỳ chạm tay vào cát'))
    o=O(); fx(o,'bao_cat_0',215,DAT+6,1.34,chan=1); [o.q(x,l,0,True,lat=a) for x,l,a in ((55,0,1),(120,2,1),(310,1,0),(385,0,0))]; v=o.ng('e_dung_0',215); tay(o,v,(114,30),2,1); L.append((o,'2. bão cát lửa dựng thành tường quanh bầy'))
    o=O(); fx(o,'bao_cat_0',150,DAT+6,1.2,chan=1,mo=.8); fx(o,'su_tu_chay_0',190,DAT+4,1.15,chan=1); o.q(390,1,2,True); o.ng('e_chay_0',270); o.tieu(362,DAT-70,4,1.35,1); L.append((o,'3. sư tử lửa xé bão lao ra, chạy cùng cô'))
    o=O(); fx(o,'su_tu_chay_0',245,DAT-20,1.15,1,chan=1); fx(o,'ranh_chay_0',215,DAT+8,1.4); [o.q(x,l,3,True) for x,l in ((60,0),(390,2))]; o.ng('e_bat_0',185,DAT-34); o.tieu(75,DAT-90,6,1.35,1); L.append((o,'4. tiêu và sư tử đi trọn một vòng quanh bầy'))
    o=O(); fx(o,'su_tu_gam_0',150,DAT+6,1.12,1,chan=1); [o.q(x,l,9,True) for x,l in ((300,1),(385,0))]; fx(o,'ranh_chay_0',330,DAT+2,.8); v=o.ng('e_dung_1',215); tay(o,v,(114,30),2,1); L.append((o,'5. một tiếng gầm, cả vòng khép lại'))
    return L
HANG=[('1. Lưu Ly Vũ (múa cận chiến, chiêu nhanh)','Vừa múa vừa cầm tiêu cháy chém xuyên bầy. Cát bị nung nên mỗi vệt chém đông thành một lưỡi thủy tinh treo giữa không. Giậm gót: tất cả vỡ cùng lúc.','Đã soát: chưa ai dùng thủy tinh. Hơi giống đao nam chiêu 2 (vết chém nổ sau) và trượng nữ chiêu 2 (sóng băng vỡ).  Đấu 1 người: ba lưỡi găm quanh một người.',r1),
 ('2. Vai Trái Đấy (đánh lừa, tiêu về từ sau lưng)','Báo trước chỗ ném rồi ném trượt. Tay không lao vào đá để giữ chân địch, tiêu vòng về kéo theo một đuôi cát lửa khổng lồ, đánh từ chỗ họ quên nhìn.','Đã soát: chưa ai đánh lừa kiểu này; cú đá giống phi tiêu nam chiêu 1.  Đấu 1 người: đối thủ phải canh hai phía cùng lúc.',r2),
 ('3. Ảo Ảnh Hoàng Sa (khống chế)','Hơi nóng dựng lên một tòa thành vàng giữa sa mạc. Địch lóa mắt quay về phía thành, cô đi ra từ sau lưng.','Đã soát: chưa ai dùng ảo ảnh sa mạc. Cùng vai khống chế với quạt nữ chiêu 4 (ru ngủ).  Đấu 1 người: thành chỉ hiện sau lưng hai người, không che ai.',r3),
 ('4. Kính Nắng (đánh xa, cô tự điều khiển)','Tiêu xoay trên cao nung cát thành tấm kính tròn, hứng nắng dồn thành cột lửa. Cô múa tới đâu cột nắng quét tới đó, mặt đất chảy thành rãnh vàng.','Đã soát: chưa ai dùng kính, tia nắng. Khác đao nữ (mặt trời lặn): đây là nắng giữa trưa.  Đấu 1 người: cột nắng đi chậm, né được nhưng bị dồn đường.',r4),
 ('5. Vạn Thiên Kiếp Hỏa (chiêu hình tượng, theo truyện)','Đêm ba mươi tên cướp năm mười sáu tuổi: một mình giữa vòng vây. Bão cát lửa dựng lên, sư tử lửa bờm mặt trời chạy cùng cô trọn một vòng.','Đã soát: chưa ai có sư tử và bão cát. Cũng là linh thú lửa như rồng, cáo, nhưng con này chạy cùng cô.  Đấu 1 người: bão ở vòng ngoài, bên trong vẫn thấy rõ hai người.',r5)]
KC=10; RW=5*W+6*KC; RH=H+34+92; TOP=84
V=Image.new('RGB',(RW,TOP+RH*5+10),(24,27,24)); d=ImageDraw.Draw(V)
d.text((KC+4,8),'Hỏa phi tiêu nữ (Nhật Sa), bộ 5 chiêu: vũ nữ sa mạc, cát cháy giữa ban ngày',font=f(32,1),fill=(255,236,190))
d.text((KC+4,52),'Phi tiêu dán đúng hình gốc. Dáng người vẽ thử cho bản phác; làm thật sẽ là động tác liền mạch, đủ 3 hướng.',font=f(19),fill=(240,170,150))
for i,(t,m,s,r) in enumerate(HANG):
    y=TOP+i*RH; d.text((KC+4,y),t,font=f(25,1),fill=(255,200,110)); d.text((KC+4,y+34),m,font=f(18),fill=(235,235,225)); d.text((KC+4,y+60),s,font=f(17),fill=(205,215,140))
    for j,(o,c) in enumerate(r()):
        x=KC+j*(W+KC); V.paste(o.v.convert('RGB'),(x,y+88)); d.rectangle((x,y+88+H,x+W-1,y+88+H+27),fill=(38,44,38)); d.text((x+8,y+89+H),c,font=f(16),fill='white')
V.save('gen_ai/tong_hop/tieu_nu_bo5_phac.png'); print(V.size)
