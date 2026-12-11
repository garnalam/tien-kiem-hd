"""Hieu ung phai dan tranh (Tho) tu PixelLab vfx_workbench (gen_ai/ket_qua/tho/vfx_dan) -> chien_dau/tho_dan_*.png.
   python tools/vfx_dan_tranh.py   (o thu muc project)
   Tam luoi giu nguyen nhu PixelLab xuat (cot x hang). Dan bay ve huong phai; ban _xuong/_len xoay san tung o 90 do
   cho dan bay xuong / len man hinh (game chon theo huong bay, chien_dau/song_am_bay.gd)."""
from PIL import Image
NGUON='gen_ai/ket_qua/tho/vfx_dan/'
# ten game: (tep nguon, rong o, cao o, cot, hang, co ban xoay)
DS={'tho_dan_song_nu':('song_am_nu.png',64,64,4,3,True),     # J/JJ nu: 3 vong song + bui da
    'tho_dan_song_nam':('song_am_nam.png',56,40,4,3,True),   # J/JJ/JJJ nam: song manh + vet gio
    'tho_dan_k_song':('k_nu_song.png',112,84,4,3,True),      # K nu "Son Ha Khuc": buc song lon cay dat
    'tho_dan_gai':('gai_dat.png',65,40,5,4,False),           # JJJ nu: cum gai dat (18 khung, chan o 32,28)
    'tho_dan_vong':('vong_chan.png',96,48,4,4,False),        # vong chan dong vang (14 khung, tam 48,24)
    'tho_dan_k_nam':('k_nam.png',120,160,5,4,False)}         # K nam "Thien Am Pha": tran do + cot song am (20 khung, chan 60,128)
for ten,(f,w,h,c,r,xoay) in DS.items():
    S=Image.open(NGUON+f).convert('RGBA'); S.save(f'chien_dau/{ten}.png')
    if xoay:
        for duoi,g in (('_xuong',-90),('_len',90)):
            o=Image.new('RGBA',(c*h,r*w))
            for i in range(c*r):
                x,y=i%c,i//c; o.paste(S.crop((x*w,y*h,x*w+w,y*h+h)).rotate(g,expand=True),(x*h,y*w))
            o.save(f'chien_dau/{ten}{duoi}.png')
    print(ten,S.size)
