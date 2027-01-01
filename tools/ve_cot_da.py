"""Vẽ hình đá cho phái Rìu (lối chơi Dựng Đá): chien_dau/cot_da.png và chien_dau/da_lan.png, chien_dau/luoi_da.png, ui/hud/kn_riu_xe_da.png. Chạy: python -I -X utf8 tools/ve_cot_da.py
cot_da: 3 dáng cột (cột) x 5 nấc (hàng): mới nhú, lên nửa, đứng, nứt sáng, sắp vỡ. Ô 48x72, chân cột ở hàng 64.
da_lan: tảng đá lăn 12 khung, ô 52x52. Đá chia mảnh theo ô gần nhất, mỗi mảnh một mặt phẳng, tô 5 nấc màu lấy theo bảng của tho_riu_k_coc."""
import math, random, struct, zlib

NAU = [(58, 36, 22), (92, 58, 32), (134, 90, 46), (178, 126, 66), (214, 166, 98)]
VIEN = (28, 18, 14)
SANG = [(255, 196, 84), (255, 236, 176)]
DEN = (-0.55, 0.62, 0.56)


def ghi(ten, w, h, px):
    tho = b"".join(b"\0" + bytes(px[y * w * 4:(y + 1) * w * 4]) for y in range(h))
    def k(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    open(ten, "wb").write(b"\x89PNG\r\n\x1a\n" + k(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) + k(b"IDAT", zlib.compress(tho, 9)) + k(b"IEND", b""))


def chuan(v):
    d = math.sqrt(sum(x * x for x in v)) or 1.0
    return tuple(x / d for x in v)


def sang(n, lech=0.0):
    return max(0, min(4, int((sum(a * b for a, b in zip(n, DEN)) * 0.5 + 0.5 + lech) * 5.0)))


def vien(anh, w, h):
    """Viền tối một điểm ảnh quanh hình."""
    ra = dict(anh)
    for (x, y) in anh:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            p = (x + dx, y + dy)
            if p not in anh and 0 <= p[0] < w and 0 <= p[1] < h:
                ra[p] = VIEN
    return ra


def cot(rng, cao, rong, nghieng, nut):
    """Cột đá: thân thon, vài khối chồng lệch nhau, đỉnh vát nhọn. nut 0..3: khe sáng lan dần. Trả về {(x, y): màu}, gốc (0, 0) ở chân, y đi lên."""
    hat = [(rng.uniform(-1.5, 1.5), rng.uniform(-3, cao), rng.uniform(-0.75, 0.75), rng.uniform(-0.35, 0.45)) for _ in range(17)]
    thu = sorted(range(len(hat)), key=lambda i: abs(hat[i][0]) + hat[i][1] / cao * 0.9)
    vang = set(thu[:[2, 4, 7, 11][nut]])
    khoi = [0.0] + sorted(rng.uniform(0.25, 0.9) * cao for _ in range(3)) + [cao + 9.0]
    lech = [0.0] + [rng.uniform(-1.6, 1.6) for _ in khoi]
    anh = {}
    for y in range(cao):
        u = y / cao
        tang = sum(1 for k in khoi if k <= y)
        r = rong * (1.15 - 0.42 * u) + lech[tang] * 0.5
        giua = nghieng * y + lech[tang] * 0.6
        for x in range(-int(rong * 1.5) - 2, int(rong * 1.5) + 3):
            v = (x - giua) / r
            if abs(v) > 1 or y > cao - 1 - abs(v + 0.35) * 9.0:      # đỉnh nhọn lệch
                continue
            a = v * math.pi / 2
            gan = sorted((math.hypot((a - e[0]) * 1.35, (y - e[1]) / 8.5), i) for i, e in enumerate(hat))
            e = hat[gan[0][1]]
            n = chuan((math.sin(a) * 0.75 + e[2], e[3], 0.55 * math.cos(a) + 0.35))
            mau = NAU[sang(n, -0.16 - 0.12 * (1 - u))]
            if gan[1][0] - gan[0][0] < 0.13:
                if gan[0][1] in vang and gan[1][1] in vang or nut == 3 and gan[0][1] in vang:
                    mau = SANG[1] if nut == 3 else SANG[0]
                else:
                    mau = NAU[0]
            anh[(x, y)] = mau
    return anh


W, H, CHAN = 48, 72, 64
tam = bytearray(W * 3 * H * 5 * 4)
for c in range(3):
    DANG = [(54, 10.0, 0.04), (45, 12.0, -0.07), (61, 9.5, 0.0)][c]
    for hang in range(5):
        rng = random.Random(41 + c)
        a = cot(rng, *DANG, [0, 0, 0, 2, 3][hang])
        lo = [0.3, 0.7, 1.0, 1.0, 1.0][hang]
        lun = int(DANG[0] * (1 - lo))
        o = {}
        for (x, y), m in a.items():
            if y >= lun:
                o[(W // 2 + x, CHAN - (y - lun))] = m
        r2 = random.Random(7 + c)
        for i in range(11):      # đất đá đùn lên quanh chân
            bx, by, br = W // 2 + r2.randint(-16, 16), CHAN + r2.randint(0, 3), r2.choice((2, 2, 3))
            for dx in range(-br, br + 1):
                for dy in range(-br, 1):
                    if abs(dx) + abs(dy) <= br:
                        o[(bx + dx, by + dy)] = NAU[3 if dx + dy < -1 else 2 if dx < 1 else 1]
        for (x, y), m in vien(o, W, H).items():
            if 0 <= x < W and 0 <= y < H:
                i = ((hang * H + y) * W * 3 + c * W + x) * 4
                tam[i:i + 4] = bytes(m + (255,))
ghi("chien_dau/cot_da.png", W * 3, H * 5, tam)

O, N, R = 52, 12, 22.0
rng = random.Random(5)
hat = [chuan((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))) for _ in range(30)]
lom = [rng.uniform(0.93, 1.02) for _ in hat]
van = {3, 11, 19, 25}
tam = bytearray(O * N * O * 4)
for k in range(N):
    g = math.tau * k / N
    xoay = [(h[0] * math.cos(g) + h[1] * math.sin(g), -h[0] * math.sin(g) + h[1] * math.cos(g), h[2]) for h in hat]
    o = {}
    for y in range(O):
        for x in range(O):
            dx, dy = (x + 0.5 - O / 2) / R, -(y + 0.5 - O / 2) / R
            d = dx * dx + dy * dy
            if d > 1.15:
                continue
            n = chuan((dx, dy, math.sqrt(max(1.0 - d, 0.0))))
            s = sorted(((-sum(a * b for a, b in zip(n, h)), i) for i, h in enumerate(xoay)))
            i = s[0][1]
            if math.sqrt(d) > lom[i]:
                continue
            m = NAU[sang(chuan(tuple(0.55 * a + 0.45 * b for a, b in zip(xoay[i], n))), -0.1)]
            if s[1][0] - s[0][0] < 0.016:
                m = SANG[0] if i in van or s[1][1] in van else VIEN
            o[(x, y)] = m
    for (x, y), m in vien(o, O, O).items():
        i = (y * O * N + k * O + x) * 4
        tam[i:i + 4] = bytes(m + (255,))
ghi("chien_dau/da_lan.png", O * N, O, tam)

# luoi_da: lưỡi rìu đá chạy đầu đường xẻ (chiêu 4), 3 khung, mũi hướng sang phải. Ô 60x66, chân ở hàng 60.
LW, LH = 60, 66
tam = bytearray(LW * 3 * LH * 4)
for k in range(3):
    rng = random.Random(23)
    hat = [(rng.uniform(0, LW), rng.uniform(0, LH), rng.uniform(-0.7, 0.7), rng.uniform(-0.5, 0.5)) for _ in range(34)]
    rung = random.Random(60 + k)
    o = {}
    for y in range(LH - 6):
        for x in range(LW):
            # hai vòng tròn lệch nhau thành hình lưỡi liềm, phần đuôi kéo về bên trái
            ngoai = math.hypot((x - 14) / 38.0, (y - 34) / 32.0)
            trong = math.hypot((x + 9) / 34.0, (y - 40) / 33.0)
            if ngoai > 1 or trong < 1:
                continue
            gan = sorted((math.hypot(x - e[0], y - e[1]), i) for i, e in enumerate(hat))
            e = hat[gan[0][1]]
            m = NAU[sang(chuan((e[2] - 0.2, 0.4 + e[3], 0.6)), 0.02)]
            if gan[1][0] - gan[0][0] < 1.3:
                m = SANG[0] if (gan[0][1] + k) % 3 == 0 else NAU[0]
            if ngoai > 0.93:
                m = SANG[1]
            elif ngoai > 0.86:
                m = SANG[0]
            if trong < 1.1 and rung.random() < 0.45:
                continue
            o[(x, y)] = m
    for (x, y), m in vien(o, LW, LH).items():
        i = (y * LW * 3 + k * LW + x) * 4
        tam[i:i + 4] = bytes(m + (255,))
ghi("chien_dau/luoi_da.png", LW * 3, LH, tam)

# Hình ô chiêu 4: lưỡi đá đang xẻ đất
B = 40
o = {(x, y): (22, 27, 46) for x in range(B) for y in range(B)}
rng = random.Random(23)
hat = [(rng.uniform(0, B), rng.uniform(0, B), rng.uniform(-0.7, 0.7), rng.uniform(-0.5, 0.5)) for _ in range(20)]
for y in range(26, B):      # mặt đất
    for x in range(B):
        gan = sorted((math.hypot((x - e[0]), (y - e[1]) * 1.6), i) for i, e in enumerate(hat))
        o[(x, y)] = VIEN if gan[1][0] - gan[0][0] < 1.2 else NAU[int(hat[gan[0][1]][2] * 1.4 + 1.6)]
for x in range(0, 30):      # khe toác sau lưng lưỡi
    y0 = 33 + round(1.4 * math.sin(x * 1.1)) + (x % 5 == 0)
    r = 3 if x > 3 else 1
    for y in range(y0 - r, y0 + r + 1):
        o[(x, y)] = SANG[1] if y == y0 else SANG[0] if abs(y - y0) == 1 else VIEN
lk = {}
for y in range(B):
    for x in range(B):
        ngoai, trong = math.hypot((x - 13) / 24.0, (y - 19) / 17.5), math.hypot((x - 1) / 20.5, (y - 22) / 18.0)
        if ngoai > 1 or trong < 1:
            continue
        gan = sorted((math.hypot(x - e[0], y - e[1]), i) for i, e in enumerate(hat))
        e = hat[gan[0][1]]
        lk[(x, y)] = SANG[1] if ngoai > 0.9 else SANG[0] if ngoai > 0.82 else NAU[0] if gan[1][0] - gan[0][0] < 1.2 else NAU[sang(chuan((e[2] - 0.2, 0.4 + e[3], 0.6)), 0.05)]
o.update(vien(lk, B, B))
tam = bytearray(B * B * 4)
for (x, y), m in o.items():
    tam[(y * B + x) * 4:(y * B + x) * 4 + 4] = bytes(m + (255,))
ghi("ui/hud/kn_riu_xe_da.png", B, B, tam)
