"""Bang tu the DON DANH cho AI (giong tools/mau_tu_the.py nhung o rong hon de chua dao).
Hinh nhan lay tu KHUNG VE TAY cua nhan vat goc (fr 40-43; chem xuong/len ghep tu manh tay + manh dao ve tay
trong tools/ve_don.py) - KHONG dung tay ong tron cua ve_combo (trong gia).
Nhip theo SLYNYRD Pixelblog 56: lay da -> vung -> chem toi -> thu dao (vet chem do game ve them, khong nam trong bang).
Dao (manh 78/79) to XANH LAM dac, du dai: AI ve dung tay cam, khop co tay.
Chay: python tools/mau_don.py -> gen_ai/tu_the/don/<ten>.png + luoi_don.json"""
import os, json, numpy as np
from PIL import Image
from scipy import ndimage as nd
GOC_ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(GOC_)
RA = GOC_ + '/gen_ai/tu_the/don/'; os.makedirs(RA, exist_ok=True)
G = {'__name__': 'mau_don'}
exec(open('tools/ve_combo.py', encoding='utf8').read(), G)

LUOI = (112, 108)        # o game (px) cho moi khung don: rong, cao (do tu cac tu the ve tay, dao du dai)
CHAN = 78                # OY cua ve_combo (goc chan) nam o hang nay; ban chan thap hon OY ~8 px -> chan o hang ~86/108
NGOC = 54                # OX cua ve_combo nam o cot nay
Z = 4; COT = 2; HANG = 2; LE = 24
XANH = np.array([[24, 48, 150], [60, 130, 255]], np.uint8)   # vien dao, than dao
MAU = np.array([[40, 42, 52], [128, 132, 146], [200, 204, 214]], np.uint8)
SENT = (255, 0, 255)


def hinh_nhan(c):
    """than nguoi -> 3 tong xam (nhu bang di chuyen); dao -> xanh lam dac, vien xanh sam"""
    a = np.array(c); m = a[..., 3] > 0
    la = m & (a[..., 0] == 255) & (a[..., 1] == 0) & (a[..., 2] == 255)
    lv = m & (a[..., 0] == 0) & (a[..., 1] == 0) & (a[..., 2] == 255)
    dao = la | lv; nguoi = m & ~dao
    l = a[..., :3].astype(float) @ [.3, .55, .15]
    t = np.where(l < 60, 0, np.where(l < 120, 1, 2)); t[~nguoi] = -1
    p = np.pad(t, 1, constant_values=-1); o = t.copy()
    for y, x in zip(*np.nonzero(t >= 1)):
        w = p[y:y + 3, x:x + 3].ravel(); w = w[w >= 1]; o[y, x] = np.bincount(w).argmax()
    out = np.zeros_like(a); out[nguoi, :3] = MAU[o[nguoi]]; out[m, 3] = 255
    out[nguoi & ~nd.binary_erosion(nguoi), :3] = (30, 30, 40)
    out[la, :3] = XANH[1]; out[dao & ~nd.binary_erosion(dao), :3] = XANH[0]; out[lv, :3] = XANH[0]
    return out

def cat_o(c, lat):
    """o 150 cua ve_combo (goc chan OX=75, OY=112) -> o LUOI: goc chan o (NGOC, CHAN)"""
    if lat: c = c.transpose(Image.FLIP_LEFT_RIGHT)
    W, H = LUOI; x0 = G['OX'] - NGOC; y0 = G['OY'] - CHAN
    return c.crop((x0, y0, x0 + W, y0 + H))

DAO = {78, 79}; VET = {80, 81}
def ve_tay(parts):
    """ve khung tu manh ve tay (nhu ve_don.ve); manh dao to mau danh dau, bo manh vet chem"""
    c = Image.new('RGBA', (150, 150)); reg = G['reg']; o = G['o']
    for p in parts:
        m, x, y = p[:3]; tr = p[3] if len(p) > 3 else 0
        if m in VET: continue
        g = reg(o['im'], *o['reg'][m], tr)
        if m in DAO:
            a = np.array(g); k = a[..., 3] > 0; toi = k & ((a[..., :3].astype(int) @ [3, 6, 1]) / 10 < 60)
            a[k] = SENT + (255,); a[toi] = (0, 0, 255, 255); g = Image.fromarray(a)
        G['dan'](c, g, G['OX'] + x, G['OY'] + y)
    return c

fr = G['fr']; bo = lambda L, *m: [p for p in L if p[0] not in m]
# Nhip (SLYNYRD): lay da (giu ~100ms) | vung (vet chem do game ve, ~50ms x3) | chem toi (giu ~100ms) | thu dao
# Ngang co du 4 tu the ve tay (40 lay da, 41 vung, 43 chem toi, 33 thu ve thu the). Xuong/len chi co 3 tu the
# ve tay -> o thu 4 lap lai the chem toi (AI ve 2 ban, chon ban dep hon); khong tu che tu the thu ve.
# ten bang: (cac khung, lat?)  khung ngang goc nhin trai -> lat de quay phai nhu bang di chuyen
BO = {
    'chem1_ngang': ([fr[40], fr[41], fr[43], fr[33]], True),
    'chem1_xuong': ([G['D1'], G['D2'], G['D3'], G['D3']], False),
    'chem1_len':   ([G['U1'], G['U2'], G['U3'], G['U3']], False),
}

def ve_bang(ten, L, lat):
    khung = [ve_tay(x) for x in L]
    W = COT * LUOI[0] * Z + (COT + 1) * LE; H = HANG * LUOI[1] * Z + (HANG + 1) * LE
    out = Image.new('RGB', (W, H), (255, 255, 255)); tran = []
    for i, c in enumerate(khung):
        g0 = cat_o(c, lat); a = np.array(g0)
        tran.append(bool(a[0, :, 3].any() or a[:, 0, 3].any() or a[:, -1, 3].any() or a[-1, :, 3].any()))
        g = Image.fromarray(hinh_nhan(g0)).resize((LUOI[0] * Z, LUOI[1] * Z), Image.NEAREST)
        x = LE + (i % COT) * (LUOI[0] * Z + LE); y = LE + (i // COT) * (LUOI[1] * Z + LE); out.paste(g, (x, y), g)
    out.save(RA + ten + '.png')
    print(ten, len(khung), 'khung', 'TRAN O' if any(tran) else 'vua o', [i for i, t in enumerate(tran) if t])
    return len(khung)

def main():
    so = {ten: ve_bang(ten, ds, lat) for ten, (ds, lat) in BO.items()}
    json.dump(dict(o=[LUOI[0] * Z, LUOI[1] * Z], le=LE, cot=COT, hang=HANG, ti_le_goc=Z, chan=CHAN, ngoc=NGOC, so_khung=so),
              open(RA + 'luoi_don.json', 'w'), indent=1)

if __name__ == '__main__': main()
