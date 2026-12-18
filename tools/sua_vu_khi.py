"""Sua vu khi trong tranh class bang PixelLab edit_image_pro_flash (khong tu ve).
   py tools/sua_vu_khi.py <ten>[:ref|:text] ...      vd: riu_trai_nu:ref riu_trai_nu:text
   Vao: gen_ai/ui/cay_ky_nang/do_moi/phai/t256/<ten>.png (256, tools/tranh_class_256.ps1).
   Mau vu khi: gen_ai/dau_vao/ui/cay_ky_nang/sua/mau_vk/<bo>.png (tools/mau_vu_khi.ps1, cat tu hinh don danh trong game).
   Ra: gen_ai/dau_vao/ui/cay_ky_nang/sua/thu/<ten>_vk<so>.png. Xem roi chep ban dung sang sua/<ten>.png. Can PIXELLAB_SECRET."""
import os, re, sys
from concurrent.futures import ThreadPoolExecutor
import cuoi_ngua_ai as ai

VAO = ai.G + '/gen_ai/ui/cay_ky_nang/do_moi/phai/t256/'
MAU = ai.G + '/gen_ai/dau_vao/ui/cay_ky_nang/sua/mau_vk/'
RA = ai.G + '/gen_ai/dau_vao/ui/cay_ky_nang/sua/thu/'
GIU = ' Change ONLY the weapon. Keep her/his face, hair, outfit, pose, hands, the effects, the background and the whole composition exactly the same.'

RIU_NU = ('a one-sided battle axe exactly like the reference: one huge wide crescent blade of pale pinkish steel whose curved cutting edge '
          'runs PARALLEL to the handle (a true axe, never a hoe or pick), the blade mounted on a square gold socket with a carved spiral, '
          'a short steel spike on the back side opposite the blade, a long gold handle with a gold butt cap')
RIU_NAM = ('a double-bitted battle axe exactly like the reference: two big symmetric crescent blades of grey-silver steel with engraved '
           'patterns, one on each side of the head, their curved edges PARALLEL to the handle (a true axe, never a hoe or pick), a small gold band '
           'at the centre, a long straight brown wooden handle with a gold butt cap')
QUAT_NU = ('a round flat silk hand fan (tuanshan) exactly like the reference: a full circle of cream-white silk painted with pale blue water waves, '
           'a thin dark rim and a short straight handle in her hand. It is NOT a folding fan, no ribs, not pink')
# ten: (bo hinh lam mau, mo ta)
VIEC = {
    'riu_trai_nu': ('tho_riu_nu', f'Redraw the axe she swings overhead as {RIU_NU}. The handle stays in her two hands, the blade at the top left.'),
    'riu_phai_nu': ('tho_riu_nu', f'Redraw the axe she drives into the ground as {RIU_NU}. Handle in her two hands, the axe head at the lower right on the ground.'),
    'riu_trai_nu2': ('tho_riu_nu', f'Redraw the axe she swings overhead as {RIU_NU}. AXE GEOMETRY: the straight gold handle goes from her two hands up and back '
                     'to the upper left and passes THROUGH the square gold socket, ending in a small gold tip just beyond it. The wide crescent blade sticks out '
                     'SIDEWAYS from the socket, at a right angle to the handle, pointing toward the ground in front of her (the direction of the blow); its long '
                     'curved cutting edge is parallel to the handle. The steel spike sticks out of the opposite side of the socket. Like a woodcutter raising an axe.'),
    'riu_phai_nu2': ('tho_riu_nu', f'Redraw the axe she drives into the ground as {RIU_NU}. AXE GEOMETRY: the straight gold handle goes from her two hands down '
                     'to the right and passes THROUGH the square gold socket, ending in a small gold tip just beyond it. The wide crescent blade sticks out '
                     'SIDEWAYS from the socket at a right angle to the handle, pointing DOWN, and its long curved cutting edge, parallel to the handle, is buried in '
                     'the cracked glowing ground. The steel spike sticks out of the top of the socket, pointing up.'),
    'riu_trai_nam': ('tho_riu', f'Redraw the axe he lifts overhead as {RIU_NAM}. Handle vertical in his two hands, the head at the top.'),
    'riu_phai_nam': ('tho_riu', f'Redraw the axe he drives into the ground as {RIU_NAM}. Handle in his two hands, the axe head at the lower right on the ground.'),
    'kiem_trai_nam': ('kim_kiem_nam', 'Redraw the sword he holds as a huge straight double-edged greatsword exactly like the reference: a wide silver steel blade '
                      'with straight parallel edges and a pointed tip, a broad gold crossguard, a gold hilt. It is NOT curved, NOT a katana, no scabbard. '
                      'He grips the hilt with both hands at his hip, the long straight blade pointing up and back to the upper left.'),
    'tieu_trai_nam': ('hoa_tieu4_nam', 'Redraw the throwing star in his raised hand as a large four-pointed star shuriken exactly like the reference: '
                      'four long sharp straight points, dark black steel with glowing red-orange edges and a round hub. Keep the purple shadow figure and its own purple star.'),
    'tieu_trai_nu': ('hoa_tieu4', 'Redraw the throwing star in her raised hand as a golden four-bladed shuriken exactly like the reference: four curved golden '
                     'crescent blades swirling like a pinwheel around a small round hub. Keep the purple shadow figure and its own purple star.'),
    'quat_trai_nu': ('thuy_quat', f'Redraw the fan in her raised hand as {QUAT_NU}.'),
    'quat_phai_nu': ('thuy_quat', f'Redraw the fan in her lowered hand as {QUAT_NU}.'),
    'quat_trai_nam': ('thuy_quat_nam', 'Redraw the fan in his raised hand as a large open folding war fan exactly like the reference: white silk leaves painted '
                      'with pale blue water waves, thin steel-blue ribs, a dark blue outer edge. Not pink, no flowers on it.'),
    'dao_phai_nu': ('hoa_dai_dao_nu', 'Redraw the blade of her guandao (long-handled Chinese glaive) exactly like the reference: a broad curved blade of '
                    'glowing crimson-red steel with a flame-shaped back edge and a gold guard, NOT silver. The long dark red pole with gold bands stays in her hand.'),
}


def lam(viec):
    ten, cach, seed = (viec.split(':') + ['', ''])[:3]
    cach = cach or 'ref'
    bo, mo = VIEC[ten]
    ten = ten.rstrip('0123456789') if ten not in os.listdir(VAO) and ten[-1].isdigit() else ten
    os.makedirs(RA, exist_ok=True)
    lan = 1
    while True:  # giu cho so lan bang tep rong (O_EXCL) de cac luong chay song song khong trung ten
        try:
            if not os.path.exists(RA + f'{ten}_vk{lan}.png'):
                os.close(os.open(RA + f'{ten}_vk{lan}_0.png', os.O_CREAT | os.O_EXCL))
                break
        except FileExistsError:
            pass
        lan += 1
    u = ai.tai_len(VAO + ten + '.png')
    tham = dict(image_url=u, description=mo + GIU, no_background=False, seed=int(seed or 0))
    if cach == 'ref':
        tham.update(method='reference', reference_image={'url': ai.tai_len(MAU + bo + '.png')},
                    description='Use the weapon design from the reference image (same shape, colours and proportions). ' + mo + GIU)
    else:
        tham.update(method='text')
    t = ai.mcp('edit_image_pro_flash', tham)
    m = re.search(r'[0-9a-f]{8}-[0-9a-f-]{27}', t)
    if not m:
        raise RuntimeError(ten + ': ' + t[:400])
    print(ten, cach, lan, m.group(0), flush=True)
    ai.cho_xong(m.group(0), RA + f'{ten}_vk{lan}_' + '{}.png', 1)
    os.replace(RA + f'{ten}_vk{lan}_0.png', RA + f'{ten}_vk{lan}.png')
    print(ten, 'xong', lan, cach, flush=True)


if __name__ == '__main__':
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(lam, sys.argv[1:]))
    print(ai.mcp('get_balance', {}).split('\n')[1])
