"""Cho tranh class (man Khai Danh) cu dong: vong lap 8 khung 256x256 bang PixelLab animate_image.
   python tools/dong_tranh_class.py thuong_trai_nam thuong_phai_nam
   Vao: gen_ai/ui/cay_ky_nang/do_moi/phai/t256/<ten>.png (tools/tranh_class_256.ps1).
   Ra:  gen_ai/ui/cay_ky_nang/do_moi/phai/dong_<ten>_<i>.png (i = 0..8; 0 la tranh goc, 8 gan giong 0).
   Can bien moi truong PIXELLAB_SECRET. Da co du khung thi bo qua, muon gen lai thi xoa khung cu."""
import os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import cuoi_ngua_ai as ai

P = ai.G + '/gen_ai/ui/cay_ky_nang/do_moi/phai/'
# Dung viet 'pulses brighter': PixelLab lam loe trang dot ngot (Than Thuong nam bi, phai gen lai).
# Mo ta chuyen dong: nguoi gan nhu dung yen, suc manh phia sau chuyen dong
LOI = {
    'thuong_trai': 'The hero holds the lunging pose almost still, only breathing; the plume, hair, cape and red tassel stream softly in the wind; the blue dragon of light ripples and flows along the spear, its mane flickers like flame; blue speed streaks rush past behind. The spear stays perfectly straight and fixed. Ends in exactly the same pose.',
    'thuong_phai': 'The hero stands still, only breathing; the plume, hair, cape and red tassel move softly in the wind; the giant golden spear of light behind him glows with constant unchanging brightness while small golden sparks rise from it; the clouds drift slightly. Both spears stay perfectly straight and fixed. Ends in exactly the same pose.',
}


def thu_nho(vao, ra):
    lenh = (f"Add-Type -A System.Drawing;$v=[Drawing.Image]::FromFile('{vao}');$r=New-Object Drawing.Bitmap 256,256,([Drawing.Imaging.PixelFormat]::Format24bppRgb);"
            "$g=[Drawing.Graphics]::FromImage($r);$g.Clear([Drawing.Color]::FromArgb(6,6,14));$g.InterpolationMode='HighQualityBicubic';$g.PixelOffsetMode='HighQuality';"
            f"$g.DrawImage($v,0,0,256,256);$g.Dispose();$r.Save('{ra}')")
    subprocess.run(['powershell', '-NoProfile', '-Command', lenh], check=True)


def lam(ten):
    mau = P + f'dong_{ten}_{{}}.png'
    if all(os.path.exists(mau.format(i)) for i in range(9)):
        return print(ten, 'da co')
    u = ai.tai_len(P + f't256/{ten}.png')
    t = ai.mcp('animate_image', dict(first_frame_url=u, last_frame_url=u, frame_count=8, no_background=False, action=LOI[ten.rsplit('_', 1)[0]]))
    m = re.search(r'[0-9a-f]{8}-[0-9a-f-]{27}', t)
    if not m:
        raise RuntimeError(t[:300])
    print(ten, m.group(0), flush=True)
    ai.cho_xong(m.group(0), mau)
    print(ten, 'xong', flush=True)


if __name__ == '__main__':
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(lam, sys.argv[1:]))
    print(ai.mcp('get_balance', {}))
