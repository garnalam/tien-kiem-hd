"""Lam not 7 vu khi theo bang da duyet (13/12): Thuy truong nam/nu, Thuy quat nu, Hoa dai dao nam, Hoa tieu4 nam, Tho dan nam/nu.
   Nhan vat goc o tai khoan PixelLab cu thi nhap lai 8 huong (import 0.25 luot) roi create_character_state (15 luot).
   Ra: gen_ai/ve_lai/vk_<ten>/dl (thu muc Vu_khi_moi/rotations); id o vk_<ten>/id.txt
   python tools/vu_khi_7.py [ten ...]"""
import json, os, re, subprocess, sys, time, zipfile
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as a
import nhan_vat_pixellab as n

G = a.G
HUONG = ['south', 'south-east', 'east', 'north-east', 'north', 'north-west', 'west', 'south-west']
GIU = '; keep the face, hair, outfit, colors and pose exactly the same, only the weapon changes'
VK = {
    'thuy_truong': ('his', 'replace the staff on his back with a long staff whose head is a carved blue-silver dragon head holding a glowing white pearl in its open jaws, carried diagonally on his back in the same place'),
    'thuy_truong_nu': ('her', 'replace the staff on her back with a long slender silver staff topped by a large crescent moon ornament cradling a clear crystal water-drop gem, carried diagonally on her back in the same place'),
    'thuy_quat': ('her', 'replace the fan on her back with a large round silk fan: a circular pale silk fan face painted with blue ocean waves, a short dark wooden handle and a small blue tassel, carried on her back in the same place'),
    'hoa_dai_dao': ('his', 'replace the glaive on his back with a heavy guandao: a long dark red shaft and a very large broad curved steel blade engraved with a golden dragon, a red tassel at the base of the blade, carried diagonally on his back in the same place'),
    'hoa_tieu4_nam': ('his', 'replace the throwing star on his back with a large four-bladed throwing star of black iron whose four blade edges glow red-hot, carried on his back in the same place'),
    'tho_riu': ('his', 'replace the axe on his back with ONE enormous heavy single-bladed mountain-splitter battle axe: a massive wide crescent blade of dark bronze and rough grey stone, bigger than his whole head and wider than his shoulders, a very thick dark iron-banded wooden haft with a heavy bronze pommel, carried diagonally across his back in the same place, the whole haft clearly visible lying ON TOP of the cloak, not hidden under it'),
    'tho_dan_nam': ('his', 'replace the zither on his back with a long guzheng zither of dark walnut wood decorated with carved bronze dragons, carried diagonally on his back in the same place'),
    'tho_dan_nu': ('her', 'replace the zither on her back with a long guzheng zither of red lacquered wood painted with golden flowers, carried diagonally on her back in the same place'),
}


def nguon(ten):
    B = n.BO[ten]; st = B.get('ghep', {}).get('co', B['trang_thai'])
    m = json.load(open(f"{G}/{B['dl']}/metadata.json"))
    i = {s['folder']: s['character']['id'] for s in m['states']}.get(st)
    if i and a.mcp('get_character', {'character_id': i}).startswith('status: completed'):
        return i
    # tai khoan cu: nhap lai 8 huong co san
    r = f"{G}/{B['dl']}/{st}/rotations"
    u = {h: a.tai_len(f'{r}/{h}.png') for h in HUONG}
    t = a.mcp('create_character', dict(mode='v3', name=f'{ten} nhap', description=f'chibi xianxia hero {ten}',
                                        reference_image_url=u['south'], direction_images={h: u[h] for h in HUONG[1:]}))
    i = re.search(r'([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})', t)
    if not i: raise RuntimeError(f'{ten} nhap loi: {t[:300]}')
    i = i.group(1); cho(i); print(ten, 'da nhap', i, flush=True)
    return i


def cho(i):
    for _ in range(120):
        t = a.mcp('get_character', {'character_id': i})
        if t.startswith('status: completed') and not re.search(r'(?im)^pending jobs', t): return
        if 'failed' in t[:60]: raise RuntimeError(t[:300])
        time.sleep(10)


def lam(ten):
    ra = f'{G}/gen_ai/ve_lai/vk_{ten}'
    if os.path.exists(ra + '/dl/Vu_khi_moi'): return
    try:
        goc = nguon(ten)
        t = a.mcp('create_character_state', dict(character_id=goc, edit_description=VK[ten][1] + GIU, state_name='Vu khi moi'))
        i = re.search(r'([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})', t)
        if not i or 'error' in t.lower()[:80]: raise RuntimeError(t[:300])
        i = i.group(1); os.makedirs(ra, exist_ok=True); open(ra + '/id.txt', 'w').write(i)
        cho(i)
        subprocess.run(['curl', '-s', '-L', '-m', '300', '-H', f'Authorization: Bearer {a.TOK}',
                        f'https://api.pixellab.ai/mcp/characters/{i}/download', '-o', ra + '/dl.zip'])
        zipfile.ZipFile(ra + '/dl.zip').extractall(ra + '/dl')
        print(ten, 'xong', i, os.listdir(ra + '/dl'), flush=True)
    except Exception as e:
        print('LOI', ten, e, flush=True)


if __name__ == '__main__':
    with ThreadPoolExecutor(7) as ex:
        list(ex.map(lam, sys.argv[1:] or [k for k in VK if k != 'tho_riu']))
