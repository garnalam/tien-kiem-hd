"""Doi vu khi 8 nhan vat Kim / Moc (13/12, user duyet bang vu khi: cung loai, nam / nu tao hinh khac nhau).
   python tools/doi_vu_khi_nv8.py [ten ...]
   PixelLab create_character_state tren ban thiet ke da chot (gen_ai/ve_lai/nv8.json): giu nguyen mat, toc, ao;
   chi thay vu khi tren lung. Ra: gen_ai/ve_lai/<ten>/vk/dl/... ; id ghi gen_ai/ve_lai/<ten>/vk/id.txt"""
import json, os, re, subprocess, sys, time, zipfile
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as a

G = a.G
GIU = '; keep the face, hair, outfit, colors and pose exactly the same, only the weapon changes'
VK = {
    'kim_kiem_nam': 'replace the sword on his back with a huge broad two-handed great sword: a wide heavy steel blade with gold-plated edges, a big gold cross guard and a long gold-wrapped hilt, carried diagonally on his back',
    'kim_kiem': 'replace the sword on her back with a long slender elegant jian: a thin bright silver blade, a white jade guard and pommel and a long white silk tassel, carried diagonally on her back',
    'kim_giao': 'replace the spear on his back with a heavy red-tasseled war spear: a long dark wooden shaft, a big broad leaf-shaped steel spearhead and a thick bushy red horsehair tuft under the head, carried diagonally on his back',
    'kim_giao_nu': 'replace the spear on her back with ONE slender silver spear: a thin silver shaft, a long narrow needle-like silver spearhead and a white silk tassel, carried diagonally on her back',
    'moc_cung': 'replace the bow on his back with a large horn recurve war bow: dark horn limbs with both tips curling backward and a brown leather-wrapped grip, with his quiver of arrows, carried on his back',
    'moc_cung_nu': 'replace the bow on her back with an elegant wooden longbow wrapped in a living green vine with small leaves and little white flowers, with her quiver of green-fletched arrows, carried on her back',
    'moc_gay': 'replace the staff on her back with a long green bamboo staff with visible bamboo nodes and a jade green ring near each end, carried diagonally on her back',
}


def lam(ten):
    ra = f'{G}/gen_ai/ve_lai/{ten}/vk'
    if os.path.exists(ra + '/dl'):
        return
    goc = json.load(open(f'{G}/gen_ai/ve_lai/nv8.json', encoding='utf8'))[ten]
    t = a.mcp('create_character_state', dict(character_id=goc, edit_description=VK[ten] + GIU, state_name='Vu khi moi'))
    i = re.search(r'([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})', t)
    if not i or 'error' in t.lower()[:80]:
        print('LOI', ten, t[:300], flush=True); return
    i = i.group(1)
    os.makedirs(ra, exist_ok=True); open(ra + '/id.txt', 'w').write(i)
    for _ in range(80):
        if a.mcp('get_character', {'character_id': i}).startswith('status: completed'):
            break
        time.sleep(15)
    subprocess.run(['curl', '-s', '-L', '-m', '300', '-H', f'Authorization: Bearer {a.TOK}',
                    f'https://api.pixellab.ai/mcp/characters/{i}/download', '-o', ra + '/dl.zip'])
    zipfile.ZipFile(ra + '/dl.zip').extractall(ra + '/dl')
    print(ten, 'xong', i, flush=True)


if __name__ == '__main__':
    ds = sys.argv[1:] or list(VK)
    with ThreadPoolExecutor(7) as ex:
        list(ex.map(lam, ds))
