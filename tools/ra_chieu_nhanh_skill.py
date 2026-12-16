import re,os,sys
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',15); B=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',16); S='C:/Users/itadori-tran/AppData/Local/Temp/claude/s/sk/skill/'
src=open(S+'ky_nang/du_lieu.gd',encoding='utf8').read()
KD={k:re.findall(r'"(\w+)"',v) for k,v in re.findall(r'\t"(\w+)": \[(.*?)\]',src[src.index('const KHOI_DAU'):src.index('const SO_O')])}
def khoi(id):
    i=src.index('\t"%s": {\n'%id); j=src.index('\n\t},',i); b=src[i:j]; ten=re.search(r'ten = "(.*?)"',b)[1]
    st=[]
    for a in re.finditer(r'anh = "(kn_\w+)", so = (\d+)(.*?)(?=anh = "kn_|$)',b,re.S):
        g=lambda k,d:(lambda m: float(m[1]) if m else d)(re.search(r'\b%s = ([\d.]+)'%k,a[3][:260])); st.append((a[1],int(a[2]),g('fps',22),int(g('tu_anh',0)),int(g('den_anh',int(a[2])-1)),g('lang',0)))
    return ten,st
HE={'kim':['kim_kiem_nam','kim_kiem','kim_giao','kim_giao_nu'],'moc':['moc_cung','moc_cung_nu','moc_gay_nam','moc_gay'],'thuy':['thuy_truong','thuy_truong_nu','thuy_quat_nam','thuy_quat'],'hoa':['hoa_dai_dao','hoa_dai_dao_nu','hoa_tieu4_nam','hoa_tieu4'],'tho':['tho_riu','tho_riu_nu','tho_dan_nam','tho_dan_nu']}
TEN={'kim_kiem_nam':'Kiếm nam','kim_kiem':'Kiếm nữ','kim_giao':'Giáo nam','kim_giao_nu':'Giáo nữ','moc_cung':'Cung nam','moc_cung_nu':'Cung nữ','moc_gay_nam':'Gậy nam','moc_gay':'Gậy nữ','thuy_truong':'Trượng nam','thuy_truong_nu':'Trượng nữ','thuy_quat_nam':'Quạt nam','thuy_quat':'Quạt nữ','hoa_dai_dao':'Đại đao nam','hoa_dai_dao_nu':'Đại đao nữ','hoa_tieu4_nam':'Tiêu nam','hoa_tieu4':'Tiêu nữ','tho_riu':'Rìu nam','tho_riu_nu':'Rìu nữ','tho_dan_nam':'Đàn nam','tho_dan_nu':'Đàn nữ'}
def chuoi(nv,id,row=0):
    ten,st=khoi(id); L=[]
    for a,so,fps,x,y,lang in st:
        p=f'{S}chien_dau/{nv}_combo_{a}.png'
        if not os.path.exists(p): continue
        im=Image.open(p).convert('RGBA'); o=im.height//3
        for k in range(min(x,y),max(x,y)+1): L.append((im.crop((k*o,row*o,k*o+o,row*o+o)),max(1/fps,.03),(a,k)))
    return ten,L
if __name__=='__main__':
    C=170; DT=.04
    for he in sys.argv[1:] or HE:
        R=HE[he]; W0,H0=110+C*6,len(R)*(C+6)+8; T=[[chuoi(n,i) for i in KD[n]] for n in R]; cao=max(sum(x[1] for x in L)+.5 for r in T for _,L in r); N=int(cao/DT); A=[]
        for k in range(N):
            W=Image.new('RGB',(W0,H0),(64,78,60)); d=ImageDraw.Draw(W); t=k*DT
            for r,n in enumerate(R):
                y=r*(C+6)+4; d.text((8,y+C//2-10),TEN[n],font=B,fill='white')
                m=Image.open(f'nhan_vat/{n}_di_chuyen.png').convert('RGBA'); o=m.height//9; a=m.crop((0,2*o,o,3*o)); W.paste(a,(105+C//2-o//2,y+132-o//2-32),a); d.text((112,y+2),'Hình đang dùng',font=F,fill=(150,255,170))
                for q,(ten,L) in enumerate(T[r]):
                    u=0; im=L[-1][0] if L else None
                    for a,g,_ in L:
                        if t<u+g: im=a; break
                        u+=g
                    x=105+C*(q+1); d.rectangle((x,y,x+C-4,y+C),outline=(90,108,84)); d.text((x+5,y+2),f'{q+1}. {ten}',font=F,fill=(255,225,150))
                    if im: W.paste(im,(x+C//2-75,y+20),im)
            A.append(W)
        P=[a.quantize(220,dither=0) for a in A]; P[0].save(f'gen_ai/tong_hop/chieu5_{he}.gif',save_all=True,append_images=P[1:],duration=40,loop=0); print(he,N,[(KD[n][0],[len(L) for _,L in r]) for n,r in zip(R,T)])
