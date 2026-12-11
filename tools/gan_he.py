"""Gan he ngu hanh + ten cho kho/hinh.json, doi ten thu muc TK, ghi kho/du_lieu/*.json
   chay sau tools/gom_kho.py:  python tools/gan_he.py"""
import json,os,re,shutil,sys
K='kho'; DM=json.load(open(K+'/hinh.json',encoding='utf8'))
HE=['kim','moc','thuy','hoa','tho']
# 修仙炼妖传3: quai xep theo nhom 9 con dung ngu phuong (Bach Ho-Kim, Thanh Long-Moc, Chu Tuoc-Hoa, Ky Lan-Tho, Huyen Vu-Thuy)
X3=('Bạch Hổ|Khai Minh Thú|Khai Nguyên Thú|Thiên Tướng|Thiên Thần|Tiên Sư|Tiên Quan|Đạo Đồng|Tiên Đồng|'
    'Thanh Long|Vân Sinh Thú|Hà Sinh Thú|Phệ Hồn Thảo|Phệ Linh Thảo|Linh Chi Tinh|Tiên Chi Tinh|Phược Mộc Yêu|Thúc Mộc Yêu|'
    'Chu Tước|Cùng Kỳ|Hung Kỳ|Xích Đằng|Viêm Đằng|Viêm Bi|Giáp Bi|Hỏa Quang Thú|Hỏa Linh Thú|'
    'Kỳ Lân|Hủy|Tê|Sơn Tiêu|Sơn Quỷ|Binh Dũng|Tướng Dũng|Thạch Sư|Yêu Sư|'
    'Huyền Vũ|Hóa Xà|Mị Xà|Phiên Giang|Đảo Hải|Băng Lung|Băng Ly|Phúc Ma|Phúc Yêu|'
    'Lính Đột Quyết|Lính Đường|Cường Đạo|Mộ Dung Sương|Cửu Thiên Yêu Nữ').split('|')
X3_HE=['kim','moc','hoa','tho','thuy']
X1=('Tiểu Đổ Thần|Độc Giác Quỷ|Quỷ Thiên Binh|Hắc Vô Thường|Hoa Nữ|Song Đầu Hổ|Yêu Hồ|Đăng Lung Quái|Quỷ Hỏa|Hỏa Chủng|'
    'Khô Lâu Sĩ Binh|Ngưu Ngư|Minh Xà|Quy|Tuần Hải Tiểu Tốt|Cự Phong|Hoa Yêu|Thạc Thử|Lục Điệp|Thải Văn Chu|Ly Lực|Mộng Ma|Hắc Tinh Tinh|Xuyên Sơn Giáp|Nê Quái').split('|')
X1_HE={0:'kim',2:'kim',8:'hoa',9:'hoa',10:'kim',11:'thuy',12:'thuy',13:'thuy',14:'thuy',15:'moc',16:'moc',4:'moc',18:'moc',19:'moc',17:'tho',23:'tho',24:'tho'}
X1_THEM={28:('Thanh Long','moc'),29:('Bạch Hổ','kim'),30:('Chu Tước','hoa'),31:('Huyền Vũ','thuy'),33:('Thụ Yêu Lão Lão','moc')}
X2=('Tiểu Đổ Thần|Thiên Binh|Mộng Yểm|Hoa Yêu|Đường Lang Thương Binh|Phong|Hà Binh|Quy Tướng|Bạng Yêu|Hồ Ly Tinh|Quỷ Hỏa|-|'
    'Hồ Ly Tiểu Tốt|Nữ Xà Tinh|Thanh Diện Thương Yêu|Thần Kê|Tất Phương|Nhị Nương|Nhị Nương').split('|')
X2_HE={0:'kim',1:'kim',3:'moc',4:'moc',5:'moc',6:'thuy',7:'thuy',8:'thuy',10:'hoa',13:'thuy',15:'hoa',16:'hoa'}
TKNHOM={'tk_00':'tkvt_doi_tuong','tk_03':'tkvt_kien_truc','tk_0d':'tkvt_khac','tk_15':'tkvt_khac'}
for m in DM:
    m.update(he=None,he_nguon=None); k=m['nguon'].split('/')[-1]; g=m['game']
    if m['loai'] in TKNHOM:
        moi=TKNHOM[m['loai']]; cu=m['anh']; m['anh']=cu.replace('hinh/'+m['loai']+'/','hinh/'+moi+'/'); m['loai']=moi
        for ext in ('.png','.json'):
            a=K+'/'+cu[:-4]+ext; b=K+'/'+m['anh'][:-4]+ext
            if os.path.exists(a): os.makedirs(os.path.dirname(b),exist_ok=True); shutil.move(a,b)
    if g=='xxlyz3' and m['loai']=='quai' and k.isdigit() and int(k)<len(X3):
        i=int(k); m['ten_viet']=X3[i]
        if i<45: m['he'],m['he_nguon']=X3_HE[i//9],'goc'
    elif g=='xxlyz1' and m['loai']=='quai' and re.fullmatch(r'm\d+',k):
        i=int(k[1:])
        if i<len(X1): m['ten_viet']=X1[i]; m['he']=X1_HE.get(i); m['he_nguon']='ten' if i in X1_HE else None
        if i in X1_THEM: m['ten_viet'],m['he']=X1_THEM[i]; m['he_nguon']='ten'
    elif g=='xxlyz2' and m['loai']=='quai' and re.fullmatch(r'm\d+',k):
        i=int(k[1:])
        if i<len(X2) and X2[i]!='-': m['ten_viet']=X2[i]; m['he']=X2_HE.get(i); m['he_nguon']='ten' if i in X2_HE else None
    elif m['loai']=='hieu_ung':
        for a,b in (('huo','hoa'),('jin','kim'),('tu','tho')):
            if k==a: m['he'],m['he_nguon']=b,'goc'
        HU={'0':'kim','1':'kim','8':'kim','5':'moc','2':'thuy','3':'thuy','4':'thuy','10':'thuy','11':'thuy','6':'hoa','7':'hoa','9':'tho'}
        if m['he'] is None and k in HU: m['he'],m['he_nguon']=HU[k],'mat'
    if m['loai']=='quai' and m['he'] is None and m['he_nguon'] is None and m.get('he_doan') and not k.startswith(('interface','arrow','dead','magic')):
        m['he'],m['he_nguon']=m['he_doan'],'mau'
    json.dump(m,open(K+'/'+m['anh'][:-4]+'.json','w',encoding='utf8'),ensure_ascii=False)
for d in TKNHOM: shutil.rmtree(K+'/hinh/'+d,ignore_errors=True)
# tai nguyen tu ve trong game (da chuan hoa, nam san trong project)
TU_VE=[dict(ten='anh_hung_di_chuyen',anh='res://nhan_vat/di_chuyen.png',loai='tu_ve',o=[72,72],ghi='dung/di/chay 4 huong'),
       dict(ten='anh_hung_combo',anh='res://chien_dau/combo.png',loai='tu_ve',ghi='chem 3 don, chieu, hat, dam, nga, luot'),
       dict(ten='kiem_khi',anh='res://chien_dau/kiem_khi.png',loai='tu_ve',he='kim'),
       dict(ten='vet_dam',anh='res://chien_dau/vet_dam.png',loai='tu_ve',he='kim')]
json.dump(DM,open(K+'/hinh.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
json.dump(TU_VE,open(K+'/du_lieu/tu_ve.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
from collections import Counter
print(Counter((m['loai'],m['he'],m['he_nguon']) for m in DM if m['he']))
