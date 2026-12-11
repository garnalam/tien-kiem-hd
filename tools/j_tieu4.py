"""Hỏa nữ phi tiêu 4 cánh, đòn J: thân AI vẽ tay không (Khong_vu_khi/J1_nem*), phi tiêu chuẩn dán cố định.
- khung < rut: phi tiêu đeo sau lưng (gắn như di chuyển, tools/vu_khi_lung.py)
- khung trong TAY: tâm phi tiêu đặt ở nắm tay (toạ độ dò tay trên khung 128); 'sau' = nằm sau thân, 'truoc' = đè lên
- khung >= tha: tay không (phi tiêu đã bay, hiệu ứng vẽ)
Phi tiêu: nu_tieu4/moi_J/tieu.png (cắt từ hình xoay Idle north, dựng đối xứng 4 cánh).
Kết quả: nu_tieu4/dl/Ghep/animations/<J1|J2|J3|K>_t4m_<ten>/<huong>.   Chạy: python tools/j_tieu4.py [J1 J2 J3 K]"""
import os,sys,shutil
sys.path.insert(0,os.path.dirname(__file__))
import vu_khi_lung as vk
from PIL import Image
import numpy as np
DL='gen_ai/ket_qua/hoa/nu_tieu4/dl'
TIEU=Image.open('gen_ai/ket_qua/hoa/nu_tieu4/moi_J/tieu.png').convert('RGBA')
DON={  # (don, ten): (nguon, huong, rut, tha, {khung:(x,y,'sau'|'truoc')})
 # J: rut phi tieu, nem ngang tay
 ('J1','ngang'):('J1_nem_ngang','west',5,9,{5:(87,65,'sau'),6:(89,65,'sau'),7:(89,66,'sau'),8:(52,72,'truoc')}),
 ('J1','xuong'):('J1_nem_xuong','south',2,8,{2:(44,58,'sau'),3:(43,61,'sau'),4:(42,65,'sau'),5:(40,65,'sau'),6:(39,66,'sau'),7:(91,79,'truoc')}),
 ('J1','len'):  ('J1_nem_len_v3','north',4,9,{4:(39,73,'sau'),5:(37,69,'sau'),6:(36,66,'sau'),7:(56,76,'sau'),8:(81,72,'sau')}),
 # JJ: hai tay giu phi tieu gio qua dau, nem manh xuong truoc mat
 ('J2','ngang'):('J2_nem_ngang','west',3,9,{3:(58,44,'sau'),4:(68,36,'sau'),5:(77,35,'sau'),6:(77,35,'sau'),7:(71,35,'sau'),8:(40,74,'truoc')}),
 ('J2','xuong'):('J2_nem_xuong','south',3,7,{3:(64,49,'sau'),4:(64,38,'sau'),5:(64,37,'sau'),6:(64,34,'sau')}),
 ('J2','len'):  ('J2_nem_len','north',3,8,{3:(64,44,'sau'),4:(64,40,'sau'),5:(64,36,'sau'),6:(64,33,'sau'),7:(64,33,'sau')}),
 # JJJ: nhay len, gio phi tieu sau dau roi phong manh xuong dat phia truoc
 ('J3','ngang'):('J3_nem_ngang','west',5,11,{5:(87,50,'sau'),6:(90,49,'sau'),7:(91,49,'sau'),8:(89,49,'sau'),10:(39,86,'truoc')}),
 ('J3','xuong'):('J3_nem_xuong','south',4,7,{4:(48,35,'sau'),5:(48,33,'sau'),6:(47,32,'sau')}),
 ('J3','len'):  ('J3_nem_len_v3','north',5,10,{5:(83,41,'sau'),6:(80,42,'sau'),7:(81,43,'sau'),8:(83,58,'sau'),9:(80,59,'sau')}),
 # K: rut phi tieu tung thang len troi (luc tung phi tieu nam trong ban tay gio cao), roi dang hai tay nhu canh phuong
 ('K','ngang'):('K_nem_ngang','west',5,6,{5:(50,28,'sau')}),
 ('K','xuong'):('K_nem_xuong_v3','south',4,5,{4:(76,30,'sau')}),
 ('K','len'):  ('K_nem_len_v3','north',5,6,{5:(77,22,'sau')}),
 # K2 "Banh xe lua": xoay tron 1 vong lay da (phi tieu trong tay), nem; phi tieu bung lua lan toi dich, xoay tai cho, bay ve tay.
 # khung >= ve: da bat lai, phi tieu ve lung. Huong len ghep: khung xoay mat ra truoc lay tu ban huong xuong (cung nhan vat).
 ('K2','ngang'):('K2_ngang','west',1,8,{1:(48,72,'sau'),2:(47,73,'sau'),3:(51,68,'sau'),4:(64,65,'sau'),5:(90,60,'sau'),6:(89,62,'sau'),7:(80,68,'sau'),13:(37,74,'sau')},14),
 ('K2','xuong'):('K2_xuong','south',1,8,{1:(50,75,'sau'),2:(50,72,'sau'),3:(53,68,'sau'),4:(43,65,'sau'),5:(74,62,'sau'),6:(67,57,'sau'),7:(77,65,'sau'),14:(40,79,'sau')},15),
 ('K2','len'):  ('K2_len','north',1,7,{1:(50,73,'sau'),2:(47,68,'sau'),3:(67,57,'sau'),4:(79,64,'sau'),5:(51,72,'sau'),6:(53,68,'sau'),12:(45,62,'sau')},13),
}
NHAY={('J3','len'):{5:5,6:8,7:9,8:6}}   # ban AI huong len khong nhay: nhac ca khung len (diem anh) cho khop 2 huong kia
def dan(than,x,y,cach):
    t=Image.new('RGBA',than.size); t.alpha_composite(TIEU,(x-TIEU.width//2,y-TIEU.height//2))
    if cach=='truoc': o=than.copy(); o.alpha_composite(t); return o
    o=t; o.alpha_composite(than); return o      # sau than: than de len
def lam(khoa):
    don,ten=khoa; a,h,rut,tha,tay,*ve=DON[khoa]; ve=ve[0] if ve else 999
    src=f'{DL}/Khong_vu_khi/animations/{a}/{h}'; lung=f'{DL}/_lung/{a}/{h}'
    if os.path.isdir(lung): shutil.rmtree(lung)
    vk.lam_thu_muc(f'{DL}/Idle/rotations',f'{DL}/Khong_vu_khi/rotations',src,h,lung)
    ra=f'{DL}/Ghep/animations/{don}_t4m_{ten}/{h}'
    if os.path.isdir(ra): shutil.rmtree(ra)
    os.makedirs(ra)
    for f in sorted(os.listdir(src)):
        k=int(f[6:9]); than=Image.open(f'{src}/{f}').convert('RGBA')
        if k<rut or k>=ve: im=Image.open(f'{lung}/{f}').convert('RGBA')
        elif k in tay and (k<tha or ve<999): x,y,c=tay[k]; im=dan(than,x,y,c)
        else: im=than
        n=NHAY.get(khoa,{}).get(k)
        if n: im=im.transform(im.size,Image.AFFINE,(1,0,0,0,1,n))
        im.save(f'{ra}/{f}')
    print(don,ten,'->',ra)
if __name__=='__main__':
    for k in DON:
        if not sys.argv[1:] or k[0] in sys.argv[1:]: lam(k)
