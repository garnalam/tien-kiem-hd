"""Ve lai 8 nhan vat Kim / Moc (13/12, user: nhin thô, vỡ hạt, mắt mũi không hài hòa) theo phong cach nhom Thuy/Hoa/Tho.
   python tools/ve_lai_nv8.py [ten ...]
   PixelLab create_character pro 112 (15 luot) + style_character_id = nhan vat mau da dep, KHONG dua hinh cu vao
   (dua hinh cu lam concept thi PixelLab chep lai y nguyen ca net vo). Mo ta bang chu giu trang phuc, mau he, vu khi.
   Ra: gen_ai/ve_lai/<ten>/v3/dl/<state>/rotations/*.png, id ghi trong gen_ai/ve_lai/nv8.json."""
import json, os, re, subprocess, sys, time, zipfile
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as a

G = a.G
MAU_NU = '6400e0a1-2b5b-47df-835f-bbbcf3a71722'    # hoa_dai_dao_nu
MAU_NAM = 'e07582b2-b9e5-405f-bb5f-711ebed381e0'   # thuy_quat_nam
NV = {
    'kim_kiem': ('nu', 'young female imperial swordswoman of the Metal nation, chibi xianxia RPG heroine, long straight dark violet hair with side locks and an ornate golden crown with hanging gold tassels, white and silver plate armor with gold trim, golden shoulder guards, white and silver layered skirt panels with gold edges, silver greaves, empty hands, a broad straight jian sword with a gold guard carried diagonally on her back'),
    'kim_kiem_nam': ('nam', 'young male imperial swordsman of the Metal nation, chibi xianxia RPG hero, long silver-white hair with a tall golden crown and white plume, white and silver scale armor with gold trim and sun emblem, golden lion pauldron, navy tabard with gold sun, empty hands, a straight double-edged jian sword with a gold guard and white tassel carried on his back'),
    'kim_giao': ('nam', 'young male imperial spearman of the Metal nation, chibi xianxia RPG hero, messy black hair with a golden crown and tall white plume, white and silver scale armor with gold trim and sun emblem, golden lion pauldrons, navy blue cape, navy tabard with gold sun, silver greaves, empty hands, a long spear with a silver blade and red tassel carried diagonally on his back'),
    'kim_giao_nu': ('nu', 'young female imperial spearwoman of the Metal nation, chibi xianxia RPG heroine, dark brown hair in a high bun with a golden crown and white plume, white and silver scale armor with gold trim and sun emblem, golden lion pauldron, navy tabard with gold sun, empty hands, a long spear with a silver blade and red tassel carried diagonally on her back'),
    'moc_cung': ('nam', 'young male forest archer of the Wood nation, chibi xianxia RPG hero, tanned skin, messy brown hair tied in a high spiky ponytail with a green leaf ribbon, green eyes, cream scarf, short green hooded cloak with leaf patterns, cream tunic with brown leather belt and straps, brown trousers and leather boots, empty hands, a wooden longbow and a quiver of green-fletched arrows carried on his back'),
    'moc_cung_nu': ('nu', 'young female forest archer of the Wood nation, chibi xianxia RPG heroine, long brown hair in a high ponytail with a feather and jade beads, green headband, short green and cream leaf-layered tunic dress, leather bracers, brown boots, empty hands, a wooden longbow and a quiver of green-fletched arrows carried on her back'),
    'moc_gay': ('nu', 'young female wood staff fighter of the Wood nation, chibi xianxia RPG heroine, long straight dark brown hair in a top bun with a white flower and green leaves, small green forehead jewel, light green hanfu robe with a darker green layered skirt and a cream front panel, brown leather belt, empty hands, a long plain wooden staff carried diagonally on her back'),
    'moc_gay_nam': ('nam', 'young male druid monk of the Wood nation, chibi xianxia RPG hero, dark green hair tied in a top bun with a wooden hairpin and leaves, cream robe with a long green over-robe and bamboo leaf embroidery, large wooden prayer beads necklace, herb pouch at the belt, empty hands, a gnarled wooden staff wrapped in green vines carried diagonally on his back'),
}
SO = G + '/gen_ai/ve_lai/nv8.json'


def lam(ten):
    ra = f'{G}/gen_ai/ve_lai/{ten}/v3'
    if os.path.exists(ra + '/dl'):
        return
    gioi, mo_ta = NV[ten]
    t = a.mcp('create_character', dict(mode='pro', size=112, view='low top-down', name=f'{ten} v3',
                                       style_character_id=MAU_NU if gioi == 'nu' else MAU_NAM, description=mo_ta))
    i = re.search(r'^id: (\S+)', t, re.M)
    if not i:
        print('LOI', ten, t[:300], flush=True); return
    i = i.group(1)
    os.makedirs(ra, exist_ok=True); open(ra + '/id.txt', 'w').write(i)
    for _ in range(80):
        t = a.mcp('get_character', {'character_id': i})
        if t.startswith('status: completed'):
            break
        time.sleep(15)
    subprocess.run(['curl', '-s', '-L', '-m', '300', '-H', f'Authorization: Bearer {a.TOK}',
                    f'https://api.pixellab.ai/mcp/characters/{i}/download', '-o', ra + '/dl.zip'])
    zipfile.ZipFile(ra + '/dl.zip').extractall(ra + '/dl')
    print(ten, 'xong', i, flush=True)


if __name__ == '__main__':
    ds = sys.argv[1:] or list(NV)
    with ThreadPoolExecutor(7) as ex:
        list(ex.map(lam, ds))
    json.dump({k: open(f'{G}/gen_ai/ve_lai/{k}/v3/id.txt').read() for k in NV if os.path.exists(f'{G}/gen_ai/ve_lai/{k}/v3/id.txt')},
              open(SO, 'w'), indent=1)
