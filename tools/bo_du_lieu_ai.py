"""Gom hình ĐÃ VÀO GAME thành bộ dữ liệu dạy AI vẽ riêng (kế hoạch: docs/ai_ve_rieng.md). Chỉ cắt/ghép trên máy, không gửi đi đâu.
   python tools/bo_du_lieu_ai.py            -> du_lieu_ai/  (xóa và làm lại từ đầu mỗi lần chạy)

   phong_cach/            ảnh đơn + câu tả: vật phẩm, chân dung, ấn hệ, nhân vật đứng
   don/{vao,ra}           đòn J, JJ, JJJ, K: bảng 4x4 (16 khung, ô 128) hoặc 3x3 (9 khung, ô 192) -> don_rong/
   di_chuyen/{vao,ra}     đi, chạy: bảng 4x4
   thi/...                hai nhân vật cất riêng (THI), KHÔNG đem dạy
   bang_ke.json           mỗi cặp lấy từ hàng nào, khung nào, cửa sổ cắt ở đâu (để cắt ngược về game)

   Ảnh vào = 4 ô 512: đứng nhìn xuống / nhìn trái / nhìn lên / thế thủ cầm vũ khí theo hướng của đòn.
   Mọi ảnh phóng nguyên lần (nearest), nền hồng (255,0,255): màu xa mọi màu trong hình nhất nên tách nền dễ."""
import json, os, re, shutil
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RA = G + '/du_lieu_ai/'
NEN = (255, 0, 255)
THI = ('kim_giao_nu', 'thuy_truong')   # nữ đánh gần + nam đánh xa; binh khí của cả hai vẫn có người còn lại để học
TU = 'tkhd'                            # từ khóa gọi phong cách

# tên bộ hình -> (tả người, vũ khí, [J, JJ, JJJ, K])
NV = {
    'kim_giao': ('young man with short black hair, gold crown with a tall white plume, silver scale armor with gold shoulder guards, dark blue cape', 'a long spear with a red tassel', [
        'steps into a deep lunge and thrusts the spear straight forward, then recovers', 'turns his whole body with the spear behind his back and whips it into a low sweep', 'lifts the spear overhead and slams it down into a deep lunge', 'holds a wide stance and fires a flurry of repeated spear thrusts']),
    'kim_giao_nu': ('young woman with dark brown hair in a bun, small gold crown, silver scale armor with gold shoulder guards, white skirt', 'a slim silver spear with a white tassel', [
        'levels the spear at waist height and thrusts straight forward, then recovers', 'turns her body around the spear and sweeps it sideways', 'whirls the spear up over her shoulder and cuts down into a low guard', 'holds a wide stance and fires a flurry of repeated spear thrusts']),
    'kim_kiem_nam': ('tall man with long silver hair, gold crown with a white plume, silver and gold scale armor, dark blue waist cloth', 'a huge golden greatsword', [
        'spins his whole body once and releases a wide horizontal greatsword slash', 'cuts from low to high and finishes with the greatsword swung behind his shoulder', 'swings the greatsword left and right in wide flat slashes, ending in a low guard', 'winds up with the greatsword overhead, leaps and chops heavily to the ground']),
    'kim_kiem': ('young woman with very long purple hair, gold crown with hanging gold ribbons, white and silver armor dress with gold trim', 'a slim silver sword', [
        'steps in with a quick flat sword slash and holds the follow through', 'cuts low, then draws the sword back upright in front of her', 'spins a full turn and lands a low sword slash', 'leaps with the sword overhead and chops down, landing in a crouch']),
    'moc_cung': ('young man with messy brown hair tied with a green band, green cape, leather armor, quiver on his back', 'a wooden longbow', [
        'releases an arrow, pulls a new one from the quiver and draws the bow again', 'releases two arrows in quick succession', 'drops to one knee, releases an arrow and draws again', 'leans back, aims the bow at the sky and releases an arrow upward']),
    'moc_cung_nu': ('young woman with a very long brown ponytail, feather and green headband, short green dress, leather boots', 'a flowering vine longbow', [
        'releases an arrow, pulls a new one from the quiver over her shoulder and draws the bow again', 'releases an arrow while kicking one leg up behind her', 'kneels, releases an arrow and reloads', 'leans back, aims the bow at the sky and releases an arrow upward']),
    'moc_gay_nam': ('young man with dark green hair in a topknot with leaves, cream and green robe, brown bead collar', 'a gnarled wooden staff wrapped in vines', [
        'slides into a lunge and thrusts the staff forward', 'turns his body and swings the staff into a low sweep', 'leaps with the staff overhead and smashes it on the ground', 'spins the staff around himself, plants it upright, then twirls it again']),
    'moc_gay': ('young woman with long dark brown hair in a bun with a white flower, light green flowing robe', 'a green bamboo pole', [
        'slides into a long lunge and thrusts the bamboo pole forward', 'swings the bamboo pole from front to back in a flat arc', 'jumps and turns in the air, then strikes diagonally downward', 'twirls the bamboo pole and plants it upright in front of her']),
    'thuy_truong': ('young man with short dark blue hair in a topknot, silver hairpiece, white and blue robe with teal ribbons', 'a silver dragon head staff', [
        'draws the staff back, then lunges and points the dragon head forward', 'lifts the staff and strikes low in a long lunge', 'jumps with the staff held high and plants it upright as he lands', 'leaps with the staff raised, then lands in a wide stance with the staff stretched out']),
    'thuy_truong_nu': ('young woman with long dark purple hair and silver hair ornaments, white and blue flowing dress with teal ribbons', 'a crescent moon staff', [
        'leaps and swings the staff down, leaving an arc of water, landing in a low lunge', 'spins with the staff trailing water and rises on one leg with the staff overhead', 'leaps, then lands kneeling with the staff upright and one palm pushed forward', 'floats up with the staff raised high and one palm stretched forward']),
    'thuy_quat_nam': ('young man with long silver hair in a high ponytail, teal ribbon, white and blue robe', 'a folding ice fan', [
        'winds up and lunges low with a flat fan slash, leaving a trail of water', 'raises the fan overhead and sweeps it down in a huge arc of water', 'winds up and drives a long low lunge with his palm forward', 'turns with the fan trailing water, then thrusts it forward in a long lunge']),
    'thuy_quat': ('young woman with long dark blue hair and an ice flower, white and blue flowing dress', 'a round white fan', [
        'ducks and sweeps the fan upward, drawing a large circle of water', 'pirouettes inside a ring of water and ends in a low lunge', 'leaps with the fan overhead, twirls and lands kneeling with the fan on the ground', 'draws the fan back, then leans forward on one leg and pushes the fan out']),
    'hoa_dai_dao': ('young man with spiky dark red hair in a ponytail, gold headband, red cape, fur collar, brown and gold armor', 'a huge guandao glaive with a red tassel', [
        'winds up and releases a wide horizontal slash with an arc of fire', 'turns and sweeps the glaive low through flames, then raises the blade upright', 'leaps with the glaive behind him and chops down with a column of fire', 'twirls the glaive overhead in a ring of fire, then slashes flat']),
    'hoa_dai_dao_nu': ('young woman with long red hair, gold crown and red bows, red and black dress with a white fur collar', 'a red bladed glaive', [
        'draws circles of fire with the glaive and finishes with a low cut', 'spins the glaive low around her body, leaving flames on the ground', 'crouches, then leaps up with a rising crescent of fire', 'turns and chops the glaive down from overhead, leaving the ground burning']),
    'hoa_tieu4_nam': ('tall man with spiky red hair in a high ponytail, black face mask, black and red ninja outfit with gold trim', 'a giant four pointed shuriken', [
        'winds up and throws the giant shuriken straight ahead', 'raises the giant shuriken overhead and hurls it downward', 'spins a full turn and throws the giant shuriken', 'throws the giant shuriken from a crouch, holds his arm out and catches it as it returns']),
    'hoa_tieu4': ('young woman with long dark red hair, red ribbons, small gold crown, short red and black outfit', 'a golden four bladed shuriken', [
        'takes a wide stance, winds up and throws the shuriken straight ahead', 'hops with the shuriken overhead and hurls it downward', 'spins a full turn and throws the shuriken in a low lunge', 'throws the shuriken from a low stance, holds her arm out and catches it as it returns']),
    'tho_riu': ('strong young man with messy dark brown ponytail, gold headband, fur collar, olive cape, bronze armor', 'a huge double bladed stone axe', [
        'swings the axe around his body into a wide low slash', 'swings the axe back across his body to the other side', 'lifts the axe overhead and slams it down in a wide stance', 'spins a full turn with the axe and slams it down in a wide stance']),
    'tho_riu_nu': ('young woman with orange red hair in a long braid, gold crown and yellow bow, fur collar, bronze armor skirt', 'a huge ornate golden axe', [
        'lifts the axe overhead and chops it to the ground beside her', 'swings the axe in a wide flat slash while lunging', 'lifts the axe overhead and slams it forward, dropping to one knee', 'spins, leaps and crashes the axe down, landing on one knee']),
    'tho_dan_nam': ('tall man with long dark brown hair in a topknot, brown robe with bronze shoulder guards, cream scarf', 'a long wooden guzheng zither', [
        'hugs the zither and lunges with an open palm, leaving a golden trail', 'stands the zither upright and strums it with one strong golden stroke', 'leaps with the zither flat on his arm and strikes the strings as he lands', 'floats cross legged playing the zither, then throws both arms up']),
    'tho_dan_nu': ('young woman with long dark red hair in a bun, small gold crown, fur collar, bronze top and olive skirt', 'a red guzheng zither', [
        'swings the zither behind her back on one leg and plucks the strings', 'spins with the zither overhead, then kneels and plays it', 'dives forward through the air while playing the zither', 'holds the zither upright and plucks it, then kicks and raises one arm']),
}
HUONG = [('trai', 'seen from the side, facing left'), ('xuong', 'seen from the front, facing the camera'), ('len', 'seen from behind, facing away')]
DON = ['j', 'jj', 'jjj', 'k']
DI = [('di', 3, 'walks in place, smooth looping walk cycle'), ('chay', 6, 'runs in place, smooth looping run cycle')]
HANG_DI = {'len': 0, 'xuong': 1, 'trai': 2}

# Soát bằng mắt 21/12/2026: hình game hỏng sẵn. AI học cả lỗi nên không cho vào.
BO_HANG = {
    'tho_riu_nu_jjj_len': 'rìu biến mất 8 khung',
    'kim_giao_k_len': 'giáo hai đầu nhọn, rồi tua đỏ nằm ở đuôi giáo: 7 trên 15 khung',
}
BO_KHUNG = {   # số khung trong hàng gốc
    'kim_kiem_nam_jjj_trai': {5, 6}, 'kim_kiem_nam_jjj_xuong': {9, 15}, 'kim_kiem_nam_jj_trai': {6},   # kiếm cụt, hai kiếm, kiếm hai đầu
    'kim_kiem_jj_len': {7, 8, 9, 10}, 'kim_giao_j_xuong': {6},   # hai kiếm; giáo hai đầu
    'moc_gay_jj_trai': {8, 10}, 'moc_gay_nam_jj_xuong': {4, 5, 6, 7, 8}, 'moc_gay_nam_jj_len': {9}, 'moc_gay_nam_jjj_xuong': {10, 11},   # gậy vụn, đứt, mất đầu
    'moc_gay_nam_k_trai': {13, 14, 15, 16},   # gậy hai đầu
}

VAT = {  # ui/tui_do/bt_<tên>.png
    'ban_do': 'a rolled parchment map', 'cung': 'a red and gold bow', 'dai_dao': 'a guandao glaive with a gold dragon guard', 'dai_lung': 'a leather belt with a jade buckle',
    'dan_tranh': 'a dark wooden zither', 'gay': 'a gnarled wooden staff', 'giap': 'a golden chest armor with red cloth', 'giay': 'a pair of brown leather boots with gold trim',
    'giay_vang': 'a yellow paper talisman with red writing', 'giot_nuoc': 'a blue water drop', 'khien': 'a round dark shield with a golden lion face', 'kiem': 'a sword with a red grip',
    'kiem_cheo': 'two crossed swords', 'la_thuoc': 'a sprig of green herb leaves', 'linh_thach': 'a purple spirit crystal', 'mu': 'a golden helmet with a red plume',
    'ngoc_bich': 'a raw green jade stone', 'ngoc_boi': 'a round jade pendant with a red cord', 'nhan': 'a silver ring with a green gem', 'nhan_sam': 'a ginseng root with green leaves',
    'qua_do': 'a bunch of red berries', 'quang_lam': 'a cluster of blue ore crystals', 'quang_sat': 'a pile of grey iron ore', 'quang_vang': 'a pile of gold ore',
    'quat': 'an open folding fan', 'riu': 'a dark double bladed axe', 'sach_lam': 'a blue bound book', 'sach_tim': 'a purple bound book with a gold emblem',
    'thach_anh_tim': 'a cluster of purple crystals', 'thu_tin': 'a letter with a red wax seal', 'thuoc_do': 'a round potion bottle with red liquid', 'thuoc_tim': 'a potion bottle with purple liquid',
    'thuoc_xanh': 'a round potion bottle with blue liquid', 'thuong': 'a spear with a red tassel', 'tieu_4': 'a four bladed steel shuriken', 'truong_thuy': 'a blue water staff',
    'vang': 'a pile of gold ingots and coins', 'canh': 'a golden wing',
}
MAT = {  # ui/hoi_thoai/cd_<tên>.png
    'ba_gia': 'an old woman with grey hair in a bun and a kind smile', 'ban_nam': 'a middle aged merchant man with a black beard and brown robe', 'ban_nu': 'a young merchant woman with black hair in a bun and a pink robe',
    'dau_bep': 'a young cook with a white headband and white robe', 'lam_xiec': 'a young acrobat with spiky brown hair, a red headband and a yellow vest', 'linh_tuan': 'a city guard in a black helmet with a red plume',
    'phu_ganh': 'a porter with a straw hat and a bamboo carrying pole', 'thu_sinh': 'a young scholar with a topknot and a blue robe', 'tieu_thu': 'a young noble lady with long black hair and purple flowers',
    'tre_con': 'a little girl with two hair buns, red ribbons and a red robe',
}
AN = {'hoa': 'a burning flame', 'kim': 'a golden lightning bolt', 'moc': 'two green leaves', 'tho': 'brown mountains', 'thuy': 'a blue water swirl'}   # ui/chon_nv/an_<tên>.png


def mo(p):
    """Mở ảnh, ép trong suốt về có/không (hình game vốn không có điểm nửa trong suốt)."""
    im = Image.open(G + '/' + p).convert('RGBA')
    im.putalpha(im.getchannel('A').point(lambda a: 255 if a > 127 else 0))
    return im


def lo_thung(m, toi_da=4):
    """Các lỗ trong suốt nằm kín trong thân, to nhất `toi_da` điểm. m: True ở chỗ có hình. Khe lớn hơn (dây cung, kẽ tay) là thật, để nguyên."""
    p = np.pad(m, 1); canh = p[:-2, 1:-1].astype(int) + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]
    xong, ra = set(), []
    for y, x in zip(*(v.tolist() for v in np.nonzero(~m & (canh >= 2)))):
        if (y, x) in xong: continue
        lo, cho = {(y, x)}, [(y, x)]
        while cho and len(lo) <= toi_da:
            a, b = cho.pop()
            for u, v in ((a - 1, b), (a + 1, b), (a, b - 1), (a, b + 1)):
                if not (0 <= u < m.shape[0] and 0 <= v < m.shape[1]): lo.update((-1, -i) for i in range(toi_da + 1)); break   # thông ra ngoài
                if not m[u, v] and (u, v) not in lo: lo.add((u, v)); cho.append((u, v))
        xong |= lo
        if len(lo) <= toi_da: ra.append(sorted(lo))
    return ra


def va(im):
    """Vá các lỗ nhỏ đó bằng màu điểm bên cạnh (game nhìn xuyên xuống đất, ở đây thì thành chấm hồng)."""
    q = np.array(im)
    for lo in lo_thung(q[..., 3] > 0):
        for y, x in lo:
            ke = [c for c in (q[y - 1, x], q[y + 1, x], q[y, x - 1], q[y, x + 1]) if c[3]]
            q[y, x] = sorted(ke, key=lambda c: int(c[:3].sum()))[(len(ke) - 1) // 2] if ke else q[y, x - 1]
    return Image.fromarray(q)


def hop(ks):
    """Khung bao chung của nhiều khung cùng cỡ."""
    bs = [b for b in (k.getbbox() for k in ks) if b]
    return min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)


def cua_so(b, o):
    """Góc trái trên của cửa sổ o x o: giữa theo chiều ngang, đáy cách mép 2 điểm."""
    return (b[0] + b[2] - o) // 2, b[3] + 2 - o if b[3] - b[1] <= o - 2 else b[1]


def dat(nen, im, goc, o, cho, lan):
    c = Image.new('RGBA', (o, o)); c.alpha_composite(im.crop((goc[0], goc[1], goc[0] + o, goc[1] + o)))
    c = c.resize((o * lan, o * lan), Image.NEAREST); nen.paste(c, cho, c)


def bang(ks, luoi, o, lan):
    im = Image.new('RGB', (luoi * o * lan,) * 2, NEN); goc = cua_so(hop(ks), o)
    for i, k in enumerate(ks): dat(im, k, goc, o, (i % luoi * o * lan, i // luoi * o * lan), lan)
    return im, goc


def chon(co, can, trung):
    """Chọn `can` khung trải đều, giữ khung đầu, khung cuối và khung trúng đòn."""
    n = len(co)
    if n <= can: return co
    ks = [co[round(i * (n - 1) / (can - 1))] for i in range(can)]
    if trung in co[1:-1] and trung not in ks: ks[min(range(1, can - 1), key=lambda i: abs(ks[i] - trung))] = trung
    return ks


def ghi(im, p, chu=None):
    os.makedirs(os.path.dirname(p), exist_ok=True); im.save(p)
    if chu: open(p[:-4] + '.txt', 'w', encoding='utf8').write(chu)


def nhan_vat(nv):
    ke = []
    ta, vk, tac = NV[nv]; cha = RA + ('thi/' if nv in THI else '')
    t = open(f'{G}/chien_dau/{nv}_combo.gd', encoding='utf8').read()
    cot = int(re.search(r'COT := (\d+)', t)[1]); hang = int(re.search(r'\bHANG := (\d+)', t)[1])
    dong = [l for l in t.split('\n') if l.startswith('\t{gio')]
    so = [len(re.search(r'gio = \[([^\]]*)\]', l)[1].split(',')) for l in dong]
    trung = [int(re.search(r'trung = (\d+)', l)[1]) for l in dong]
    tam = mo(f'chien_dau/{nv}_combo.png'); w, h = tam.width // cot, tam.height // hang
    di = mo(f'nhan_vat/{nv}_di_chuyen.png'); o = di.height // 9
    lay = lambda r, k: va(tam.crop((k * w, r * h, k * w + w, r * h + h)))
    lay_di = lambda r, k: va(di.crop((k * o, r * o, k * o + o, r * o + o)))

    def anh_vao(h_i):
        im = Image.new('RGB', (1024, 1024), NEN)
        for i, k in enumerate([lay_di(1, 0), lay_di(2, 0), lay_di(0, 0), lay(h_i * 3, 0)]):
            dat(im, k, cua_so(k.getbbox(), 128), 128, (i % 2 * 512, i // 2 * 512), 4)
        return im

    def cap(thu_muc, ten, h_i, ks, luoi, o_, chu, them):
        im, goc = bang(ks, luoi, o_, 2)
        ghi(im, f'{cha}{thu_muc}/ra/{ten}.png', f'{TU} sprite sheet of the character in the reference image. {ta}, with {vk}. The character {chu}, {HUONG[h_i][1]}. '
            f'{len(ks)} animation frames in a {luoi}x{luoi} grid, read left to right and top to bottom' + (', the unused cells are empty' if len(ks) < luoi * luoi else '') + '. Flat magenta background.')
        ghi(anh_vao(h_i), f'{cha}{thu_muc}/vao/{ten}.png')
        ke.append(dict(ten=ten, bo=thu_muc, thi=nv in THI, luoi=luoi, o=o_, goc=goc, **them))

    for d in range(4):
        for h_i in range(3):
            r = 9 + h_i if d == 3 else h_i * 3 + d
            ten = f'{nv}_{DON[d]}_{HUONG[h_i][0]}'
            if ten in BO_HANG: print('bỏ', ten, '-', BO_HANG[ten]); continue
            co = [k for k in range(so[r]) if k not in BO_KHUNG.get(ten, ())]; b = hop([lay(r, k) for k in co]); m = max(b[2] - b[0], b[3] - b[1])
            if m > 192: print('bỏ', ten, 'rộng', m, '> 192'); continue
            luoi, o_ = (4, 128) if m <= 128 else (3, 192)
            ks = chon(co, luoi * luoi, trung[r])
            cap('don' if luoi == 4 else 'don_rong', ten, h_i, [lay(r, k) for k in ks], luoi, o_, tac[d], dict(tam=f'chien_dau/{nv}_combo.png', hang=r, khung=ks, co_khung=[w, h], tong_khung=so[r]))
    for kieu, r0, chu in DI:
        for h_i, (hu, _) in enumerate(HUONG):
            r = r0 + HANG_DI[hu]
            cap('di_chuyen', f'{nv}_{kieu}_{hu}', h_i, [lay_di(r, k) for k in range(16)], 4, 128, chu, dict(tam=f'nhan_vat/{nv}_di_chuyen.png', hang=r, khung=list(range(16)), co_khung=[o, o], tong_khung=16))
    don(lay_di(1, 0), f'nguoi_{nv}', f'full body of a {ta}, with {vk} on the back, standing, facing the camera', cha)
    return ke


def don(im, ten, chu, cha=RA):
    """Một hình đứng yên -> ảnh 1024, phóng nguyên lần to nhất vừa khung 960."""
    im = im.crop(im.getbbox()); k = 960 // max(im.size); im = im.resize((im.width * k, im.height * k), Image.NEAREST)
    n = Image.new('RGB', (1024, 1024), NEN); n.paste(im, ((1024 - im.width) // 2, (1024 - im.height) // 2), im)
    ghi(n, f'{cha}phong_cach/{ten}.png', f'{TU}. {chu}, flat magenta background')


def chep_cau_hinh(ke):
    """Chép tệp cấu hình dạy, điền 6 câu thi (câu tả thật của nhân vật cất riêng + ảnh vào của họ)."""
    mau = []
    for k in ke:
        if k['ten'] in [nv + c for nv in THI for c in ('_j_trai', '_jjj_trai', '_k_xuong')]:
            chu = open(f"{RA}thi/{k['bo']}/ra/{k['ten']}.txt", encoding='utf8').read()
            mau.append(f"          - \"{chu} --ctrl_img /workspace/du_lieu_ai/thi/{k['bo']}/vao/{k['ten']}.png\"")
    for f in ('1_phong_cach.yaml', '2_don_danh.yaml'):
        t = open(f'{G}/tools/ai_ve_rieng/{f}', encoding='utf8').read().replace('__MAU_THI__', '\n'.join(mau))
        open(RA + f, 'w', encoding='utf8', newline='\n').write(t)


def main():
    if os.path.isdir(RA):
        assert os.path.exists(RA + 'bang_ke.json') or not os.listdir(RA), 'du_lieu_ai/ có thứ khác, không dám xóa'
        for x in ('phong_cach', 'don', 'don_rong', 'di_chuyen', 'thi'): shutil.rmtree(RA + x, ignore_errors=True)
    os.makedirs(RA, exist_ok=True)
    open(RA + '.gdignore', 'w').close(); open(RA + '.gitignore', 'w').write('*\n')   # Godot không nạp, git không chép (làm lại được)
    with ProcessPoolExecutor(6) as ex: ke = [k for ks in ex.map(nhan_vat, NV) for k in ks]
    for k, v in VAT.items(): don(mo(f'ui/tui_do/bt_{k}.png'), 'vat_' + k, f'game item icon of {v}, centered')
    for k, v in MAT.items(): don(mo(f'ui/hoi_thoai/cd_{k}.png'), 'mat_' + k, f'bust portrait of {v}, facing the camera')
    for k, v in AN.items(): don(mo(f'ui/chon_nv/an_{k}.png'), 'an_' + k, f'round bronze emblem with {v} in the middle')
    json.dump(ke, open(RA + 'bang_ke.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    chep_cau_hinh(ke)
    for x in ('phong_cach', 'don/ra', 'don_rong/ra', 'di_chuyen/ra', 'thi/don/ra', 'thi/don_rong/ra', 'thi/di_chuyen/ra', 'thi/phong_cach'):
        print(x, len([f for f in os.listdir(RA + x) if f.endswith('.png')]) if os.path.isdir(RA + x) else 0)


if __name__ == '__main__': main()
