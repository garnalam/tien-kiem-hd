"""Ve nut tron "Ky nang" cho HUD (goc phai duoi, canh 4 nut cu) bang PixelLab, lay nut Nhan vat lam goc.
   Ra gen_ai/dau_vao/ui/cay_ky_nang/nut/nut_ky_nang_<lan>.png. Chay: python tools/ve_nut_ky_nang.py <lan>"""
import os, re, sys
import cuoi_ngua_ai as ai
G = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\', '/')
lan = sys.argv[1] if len(sys.argv) > 1 else '1'
url = ai.tai_len(G + '/gen_ai/dau_vao/ui/cay_ky_nang/nut/nut_nguoi_44.png')     # nut 41 dat vao khung 44 (PixelLab can boi cua 4)
r = ai.mcp('edit_image_pro_flash', {
    'image_url': url, 'method': 'text', 'use_color_palette_correction': True,
    'description': 'Round bronze game HUD button, same size and same bronze ring frame. Replace the person silhouette emblem in '
                   'the center with a skill tree emblem: three small round nodes stacked vertically, joined by a straight line, '
                   'with one node branching to each side, embossed in the same dark bronze as the old emblem. Keep the ring border, '
                   'shading and colors identical.'})
print(str(r)[:600]); job = re.search(r'([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})', str(r)).group(1)
print('job', job)
ai.cho_xong(job, G + f'/gen_ai/dau_vao/ui/cay_ky_nang/nut/nut_ky_nang_{lan}.png', 1)
print('xong')
