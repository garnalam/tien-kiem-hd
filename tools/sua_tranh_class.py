"""Sua tranh class bi loi bang PixelLab (khong tu sua bang xu ly anh).
   python tools/sua_tranh_class.py dao_trai_nu dao_phai_nu riu_trai_nu
   Vao: gen_ai/ui/cay_ky_nang/do_moi/phai/t256/<ten>.png (tools/tranh_class_256.ps1).
   Ra:  gen_ai/dau_vao/ui/cay_ky_nang/sua/thu/<ten>_<so lan>.png. Xem roi chep ban dung sang sua/<ten>.png,
        chay lai tranh_class_256.ps1 de thay vao t256. Can bien moi truong PIXELLAB_SECRET."""
import os, re, sys
from concurrent.futures import ThreadPoolExecutor
import cuoi_ngua_ai as ai

T = ai.G + '/gen_ai/ui/cay_ky_nang/do_moi/phai/t256/'
RA = ai.G + '/gen_ai/dau_vao/ui/cay_ky_nang/sua/thu/'
# loai: edit = edit_image_pro_flash (giu buc tranh, sua mot cho, 9 luot); ve = create_image_pro 256 (10 luot)
VIEC = {
    'dao_trai_nu': ('edit', 'Fix the weapon: her guandao (long-handled Chinese glaive) must have a LONG pole, longer than she is tall. '
                    'She grips the pole near its middle with her right hand; behind her hand the dark red lacquered pole with gold bands continues '
                    'in one straight line under her arm and behind her body, and its golden butt cap sticks out behind her back on the right. '
                    'Keep the blade, her pose, face, outfit, the red slash effects and the background exactly the same.'),
    'dao_phai_nu': ('edit', 'Fix the weapon: her guandao (long-handled Chinese glaive) must have a LONG pole, longer than she is tall. '
                    'She grips the pole with her right hand; above her hand the dark red lacquered pole with gold bands continues in one straight line '
                    'up past her shoulder and ends in a golden cap above her head height. The blade stays on the ground at the lower left. '
                    'Keep her pose, face, outfit, the fire dragon, the flames and the background exactly the same.'),
    'riu_trai_nu': ('ve', 'Dramatic pixel art class illustration of the young woman from the first reference: same face, red braided ponytail '
                    'with gold ribbons, small gold crown, white fur collar, gold and brown armour, gold sash, and the same giant battle axe with a '
                    'gold head and silver blade. She stands firm facing the viewer, feet wide apart, and lifts the giant axe straight above her head '
                    'with both hands on the lower handle, blade at the top, gathering all her strength before one single blow. Behind her a huge '
                    'golden ghost axe made of light, same angle, with thin golden light streaks and sparks. Cracked dark stone ground glowing gold '
                    'at her feet. Full body, centred, filling most of the height. Deep indigo background fading to black at the edges. One hero, '
                    'no text, no frame.'),
}


def lam(ten, lan=1):
    loai, mo = VIEC[ten]
    os.makedirs(RA, exist_ok=True)
    while os.path.exists(RA + f'{ten}_{lan}.png'):
        lan += 1
    if loai == 'edit':
        u = ai.tai_len(T + ten + '.png')
        t = ai.mcp('edit_image_pro_flash', dict(image_url=u, method='text', description=mo, use_color_palette_correction=True, no_background=False))
    else:
        nv = ai.tai_len(T + 'riu_phai_nu.png')
        t = ai.mcp('create_image_pro', dict(description=mo, width=256, height=256, no_background=False, style_image_url=nv,
                   reference_images=[{'url': nv, 'usage': 'the hero: face, hair, crown, outfit, armour and the axe design'}]))  # khong dua tranh cu: PixelLab chep y bo cuc va net tho
    m = re.search(r'[0-9a-f]{8}-[0-9a-f-]{27}', t)
    if not m:
        raise RuntimeError(ten + ': ' + t[:400])
    print(ten, m.group(0), flush=True)
    ai.cho_xong(m.group(0), RA + f'{ten}_{lan}_' + '{}.png', 1)
    os.replace(RA + f'{ten}_{lan}_0.png', RA + f'{ten}_{lan}.png')
    print(ten, 'xong', lan, flush=True)


if __name__ == '__main__':
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(lam, sys.argv[1:]))
    print(ai.mcp('get_balance', {}).split('\n')[1])
