"""Dung / di / chay cho 8 nhan vat Kim, Moc thiet ke moi (13/12). Cung quy trinh 12 nhan vat cu:
  1. trang thai "Khong vu khi" tu ban co vu khi moi (gen_ai/ve_lai/nv8.json)    15 luot
  2. dong tac tren than sach, pixminimax: dung8 (8 khung), di16, chay16 (16 khung) x len/xuong/ngang   15 luot
  3. tai ZIP ca nhom ve gen_ai/ve_lai/<ten>/dl; vu khi gan co dinh tung khung o buoc sau (tools/vu_khi_lung.py)
   python tools/di_chuyen_nv8.py [ten ...]"""
import json, os, re, subprocess, sys, time, zipfile
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as a

G = a.G
ID = json.load(open(f'{G}/gen_ai/ve_lai/nv8.json', encoding='utf8'))
# (gioi: her/his, vu khi phai bo, mo ta than de AI giu dong: toc / ao bay)
NV = {
    'kim_kiem': ('her', 'NO sword and NO scabbard', 'long hair and the crown tassels sway softly'),
    'kim_kiem_nam': ('his', 'NO great sword and NO scabbard', 'long silver hair and plume sway softly'),
    'kim_giao': ('his', 'NO spear', 'the white plume and navy cape sway softly'),
    'kim_giao_nu': ('her', 'NO spear', 'the white plume and hair sway softly'),
    'moc_cung': ('his', 'NO bow and NO quiver', 'the leaf cape and scarf sway softly'),
    'moc_cung_nu': ('her', 'NO bow and NO quiver', 'the long ponytail and leaf skirt sway softly'),
    'moc_gay': ('her', 'NO staff', 'long hair and the robe sway softly'),
    'moc_gay_nam': ('his', 'NO staff', 'the robe and bead necklace sway softly'),
}
UUID = r'([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})'


def doi_xong(i, toi_da=120):
    for _ in range(toi_da):
        t = a.mcp('get_character', {'character_id': i})
        if t.startswith('status: completed') and not re.search(r'(?im)^pending jobs', t):
            return t
        time.sleep(20)
    return t


def khong_vu_khi(ten):
    f = f'{G}/gen_ai/ve_lai/{ten}/khong_id.txt'
    if os.path.exists(f):
        return open(f).read().strip()
    gt, bo, _ = NV[ten]
    t = a.mcp('create_character_state', dict(
        character_id=ID[ten], state_name='Khong vu khi', use_color_palette_from_reference=True,
        edit_description=f'exactly the same character, same pose, same face, hair, headwear, clothes and colors, but with {bo}: '
                         f'nothing at all on {gt} back or at {gt} hips, both hands empty. Keep every other pixel the same.'))
    m = re.search(UUID, t)
    if not m:
        print('LOI trang thai', ten, t[:300], flush=True); return None
    open(f, 'w').write(m.group(1)); doi_xong(m.group(1)); print(ten, 'khong vu khi', m.group(1), flush=True)
    return m.group(1)


def dong_tac(ten, i):
    gt, _, bay = NV[ten]
    tay = 'hands empty, nothing in the hands'
    VIEC = [
        ('dung8', 8, f'calm looping idle breathing, standing still in place, shoulders rise and fall gently, {bay}; {tay}',
         {'south': f'facing down toward the viewer, standing still, calm idle breathing, {bay}; {tay}',
          'north': f'seen from behind, standing still, calm idle breathing, {bay}; {tay}',
          'west': f'seen from the side facing left, head in profile, standing still, calm idle breathing, {bay}; {tay}'}),
        ('di16', 16, f'smooth looping walk cycle, relaxed confident steps, arms swinging lightly, {bay}; {tay}',
         {'south': f'facing down toward the viewer, walking toward the bottom of the screen, smooth looping walk, arms swinging lightly; {tay}',
          'north': f'seen from behind, walking away toward the top of the screen, smooth looping walk, {bay}; {tay}',
          'west': f'seen from the side facing left, head in profile, walking to the left, smooth looping walk, {bay}; {tay}'}),
        ('chay16', 16, f'smooth looping run cycle, light agile martial-arts run, body upright, arms swinging naturally, {bay}; {tay}',
         {'south': f'facing down toward the viewer, running straight toward the bottom of the screen, body upright and facing the viewer, smooth looping run; {tay}',
          'north': f'seen from behind, running straight away toward the top of the screen, body upright, smooth looping run; {tay}',
          'west': f'seen from the side facing left, running to the left, smooth looping run, {bay} behind; {tay}'}),
    ]
    for ten_a, n, mo_ta, rieng in VIEC:
        rieng = {**{h: f'facing {h}; {tay}' for h in ('east', 'south-west', 'south-east', 'north-west', 'north-east')}, **rieng}  # API doi du 8 huong
        for _ in range(12):
            t = a.mcp('animate_character', dict(character_id=i, mode='pixminimax', animation_name=ten_a,
                                                directions=['south', 'north', 'west'], frame_count=n, keep_first_frame=False,
                                                action_description=mo_ta, direction_prompts=rieng))
            if re.search(UUID, t) and 'error' not in t.lower()[:60]:
                break
            print('  cho', ten, ten_a, t[:120], flush=True); time.sleep(30)
    doi_xong(i)
    ra = f'{G}/gen_ai/ve_lai/{ten}'
    subprocess.run(['curl', '-s', '-L', '-m', '300', '-H', f'Authorization: Bearer {a.TOK}',
                    f'https://api.pixellab.ai/mcp/characters/{i}/download', '-o', ra + '/dl.zip'])
    zipfile.ZipFile(ra + '/dl.zip').extractall(ra + '/dl')
    print(ten, 'xong dong tac', flush=True)


if __name__ == '__main__':
    ds = sys.argv[1:] or list(NV)
    with ThreadPoolExecutor(8) as ex:
        ids = list(ex.map(khong_vu_khi, ds))
    for ten, i in zip(ds, ids):     # moi nguoi 9 viec, gioi han 10 viec cung luc -> lan luot tung nguoi
        if i and not os.path.isdir(f'{G}/gen_ai/ve_lai/{ten}/dl/Khong_vu_khi/animations/chay16'):
            dong_tac(ten, i)
