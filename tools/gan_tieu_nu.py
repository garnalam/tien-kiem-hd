"""Phi tiêu nữ: ảnh động duyệt vẽ cho bầy quái đứng ở chỗ định sẵn. Tệp này dò trong bảng phát lại (chien_dau/tieu_nu_hu<n>.gd) xem hình nào, đòn nào thuộc về con quái ảo thứ mấy,
để trong game giao vai đó cho quái thật (chieu_tieu_nu.gd). Ra: chien_dau/tieu_nu_gan.gd.   python -X utf8 tools/gan_tieu_nu.py"""
import re, ast, math
KX, KZ = 54.5, 29.7
MAT = ('trai', 'xuong', 'len')
# (tới, ngang) m của từng con quái ảo; giãn (tới, ngang) theo hướng; hình của con đó nằm sâu hơn nó bấy nhiêu; rộng tìm; từ giây, tới giây
G1 = {'trai': (1, 1), 'xuong': (1.35, 1.5), 'len': (1.35, 1.5)}
G4 = {'trai': (1.45, 2.6), 'xuong': (1.55, 2.1), 'len': (1.55, 2.1)}
GD = {'trai': (1, 1), 'xuong': (9 / 8.4 * 1.35, 1.5), 'len': (7.5 / 8.4 * 1.35, 1.5)}
Q = {1: [(3.0, -.6), (5.4, .55), (7.8, -.5), (4.2, 1.35), (6.6, -1.4)], 2: [(1.9, .58), (3.8, 1.16), (5.7, .58), (3.8, -1.85), (3.1, -1.0)],
     3: [(3.7, -1.2), (4.5, 1.1), (5.4, -.3), (6.1, 1.35), (6.7, -1.4)], 4: [(2.35, -.85), (2.95, .85), (3.95, -.85), (4.45, .8), (5.25, -.2)],
     5: [(2.0, .9), (2.9, -.9), (-2.1, .8), (-2.8, -1.0)]}
Q3 = [(3.3, -1.3), (4.4, 1.25), (5.5, -.7), (6.4, 1.1), (7.3, -1.05)]      # chiêu 3: chỗ đứng lúc bị lóa mắt
Q5D = [(1.1, 2.1), (-1.0, 2.7), (1.0, -2.2), (-1.2, -2.8)]
LUAT = {1: (G1, (4, 5), 70, 0, 9), 2: (G1, (2,), 30, 0, 9), 3: (GD, (3, 4), 30, 3.7, 9), 4: (G4, (50, 60), 80, 0, 9), 5: (None, (4, 5), 20, 0, 9)}


def doc(s, n): return ast.literal_eval(re.search(r'^const ' + n + r' := (.*)$', s, re.M).group(1))
def cho(h, d, l): return (d * KX, l * KZ) if h == 'trai' else (l * KX, d * KZ) if h == 'xuong' else (l * KX, -d * KZ)


def diem(so, h, q=None):
    g = LUAT[so][0] if q is None else G1; q = q or (Q5D if so == 5 and h != 'trai' else Q[so])
    return [cho(h, d * (g[h][0] if g else 1), l * (g[h][1] if g else 1)) for d, l in q]


def gan(so, h, B, V, P, off, rong, t0, t1, mau=None, A=None):
    sai = 9 if so == 4 and h != 'trai' else .8      # chiêu 1, 4: vệt chém lệch tới lui một chút so với con quái, đánh dọc thì thành lệch chiều sâu
         # nhãn từng hình; mau: (nhịp, số hình) -> vai ở hướng ngang, cho hình nổi không có chỗ đứng
    N = {}
    for k in range(len(B[h]) - 1):
        if not t0 <= k * .03 <= t1: continue
        for j in range(B[h][k], B[h][k + 1]):
            i, cx, cy, dk, mo, san = V[h][j * 6:j * 6 + 6]; w, c_ = A[i * 5 + 3:i * 5 + 5]
            if so == 1:      # lưỡi thủy tinh, mảnh vỡ: hình to, tâm ở trên con quái chừng 0,7 m
                c = [(math.dist((cx, cy + 33), p), a) for a, p in enumerate(P[:3]) if k * .03 > (.5, .8, 1.0)[a]]
                if c and min(c)[0] < 45 and max(w, c_) > 72: N[j] = min(c)[1]
                continue
            if so == 4 and min(w, c_) >= 44 and abs(w - c_) <= 4: continue      # phi tiêu trong tay, vòng sáng quanh tiêu
            c = [(abs(cx - x), a) for a, (x, y) in enumerate(P) for o in off if abs(dk - (y + o)) <= sai and abs(cx - x) < rong]
            if c: N[j] = min(c)[1]
            elif mau and dk >= 9000:
                c = [(abs(cx - P[a][0]) + 12 * abs(kk - k), a) for (kk, ii), a in mau.items() if ii == i and abs(kk - k) <= 3 and abs(cx - P[a][0]) < rong * 1.3]
                if c: N[j] = min(c)[1]
    return N


ra = ['extends RefCounted', '## Do tools/gan_tieu_nu.py tự tạo. Hình nào, đòn nào của ảnh động duyệt thuộc về con quái ảo thứ mấy.',
      '## GAN[chiêu][hướng]: số thứ tự hình trong bảng VE -> vai (0-4: hình trên con quái đó; 10-14: chiêu 3 lóa mắt; 20-23 vệt lửa, 30-33 tiêu bay chặng 1-4 của chiêu 2; 40: vầng sáng quanh cô chiêu 5).',
      '## CHO: chỗ đứng của từng vai (điểm duyệt); CHO_LOA: chiêu 3 lúc lóa mắt; DON: đòn thứ mấy -> vai; CUNG: chiêu 2, bốn chặng tiêu bay [dời bao nhiêu thì đi qua giữa bầy, thả tay, bay tới nơi, bắt (giây)].']
TG, TC, TL, TD, TU = {}, {}, {}, {}, {}
for so in range(1, 6):
    s = open(f'chien_dau/tieu_nu_hu{so}.gd', encoding='utf-8').read(); B, V, D, NG, A = (doc(s, x) for x in ('BUOC', 'VE', 'DON', 'NGUOI', 'ANH'))
    TG[so], TC[so], TD[so], mau, mau2 = {}, {}, {}, None, None
    for h in MAT:
        g, off, rong, t0, t1 = LUAT[so]; P = diem(so, h); N = gan(so, h, B, V, P, off, rong, t0, t1, mau, A)
        if h == 'trai': mau = {}; [mau.__setitem__((k, V[h][j * 6]), N[j]) for k in range(len(B[h]) - 1) for j in range(B[h][k], B[h][k + 1]) if j in N]
        if so == 3:
            L = diem(so, h, Q3); M = gan(so, h, B, V, L, (1,), 30, .55, 1.9, mau2, A); TL[h] = L
            if h == 'trai': mau2 = {}; [mau2.__setitem__((k, V[h][j * 6]), M[j]) for k in range(len(B[h]) - 1) for j in range(B[h][k], B[h][k + 1]) if j in M]
            N.update({j: a + 10 for j, a in M.items() if j not in N})
        if so == 2:
            tieu = lambda i: min(A[i * 5 + 3:i * 5 + 5]) >= 44 and abs(A[i * 5 + 3] - A[i * 5 + 4]) <= 4
            R, Rl = 3.8, 2.8; pt = lambda a: (R + R * math.cos(math.radians(a)), Rl * math.sin(math.radians(a))); GOC = [180, 45, -90, -225, -360]; TU[h] = []
            for i in range(4):
                a, b = pt(GOC[i]), pt(GOC[i + 1]); n = math.dist(a, b); a = (a[0] + .7 * (b[0] - a[0]) / n, a[1] + .7 * (b[1] - a[1]) / n)
                pa, pb, c = (cho(h, q[0] * G1[h][0], q[1] * G1[h][1]) for q in (a, b, (R, 0.)))
                vet = [(k, j) for k in range(len(B[h]) - 1) for j in range(B[h][k], B[h][k + 1]) if j not in N and abs(V[h][j * 6 + 3] - ((pa[1] + pb[1]) / 2 - 5)) <= 1 and k * .03 > i * .7]
                for k, j in vet: N[j] = 20 + i
                tha = min(k for k, j in vet) - 1
                # chỗ gần giữa bầy nhất trên đường bay, tính theo mét trên đất
                ux, uy = (pb[0] - pa[0]) / KX, (pb[1] - pa[1]) / KZ; wx, wy = (c[0] - pa[0]) / KX, (c[1] - pa[1]) / KZ; v = (ux * wx + uy * wy) / (ux * ux + uy * uy)
                e = (c[0] - pa[0] - v * (pb[0] - pa[0]), c[1] - pa[1] - v * (pb[1] - pa[1])); het = tha
                for k in range(tha, min(tha + 45, len(B[h]) - 1)):      # tiêu: hình nằm đúng trên đường bay, cao hơn mặt đất hơn một mét
                    u = 1 - (1 - min(1, (k - tha) * .03 / .3)) ** 2.2; x, y = pa[0] + (pb[0] - pa[0]) * u, pa[1] + (pb[1] - pa[1]) * u - 1.17 * 45.7
                    c_ = [(abs(V[h][j * 6 + 1] - x) + abs(V[h][j * 6 + 2] - y), j) for j in range(B[h][k], B[h][k + 1]) if (j not in N or N[j] < 5 and tieu(V[h][j * 6])) and V[h][j * 6 + 4] >= 97]
                    if c_ and min(c_)[0] < 34: N[min(c_)[1]] = 30 + i; het = k
                    elif k > tha + 11: break
                TU[h].append([round(e[0], 1), round(e[1], 1), round(tha * .03, 2), round(tha * .03 + .3, 2), round(het * .03, 2)])
        if so == 5:
            for k in range(len(B[h]) - 1):
                for j in range(B[h][k], B[h][k + 1]):
                    if j not in N and abs(V[h][j * 6 + 3] - NG[h][k * 3 + 2]) == 0 and abs(V[h][j * 6 + 1]) < 25: N[j] = 40
        TG[so][h] = N; TC[so][h] = P
        bo = Q3 and so == 3
        o = []
        for e in D[h]:
            PP = TL[h] if bo and e[0] < 3 else P
            o.append(-1 if so == 5 or (so == 3 and 3.2 < e[0] < 3.5) else min(range(len(PP)), key=lambda a: abs(PP[a][0] - e[1]) / KX + abs(PP[a][1] - e[2]) / KZ))
        TD[so][h] = o
        dem = {}; [dem.__setitem__(a, dem.get(a, 0) + 1) for a in N.values()]
        print(so, h, 'hình', dict(sorted(dem.items())), 'đòn', o, TU[h] if so == 2 else '')
tr = lambda P: '[' + ', '.join('Vector2(%.1f, %.1f)' % p for p in P) + ']'
ra.append('const GAN := [' + ',\n\t'.join('{' + ', '.join('"%s": {%s}' % (h, ', '.join(f'{j}: {a}' for j, a in sorted(TG[so][h].items()))) for h in MAT) + '}' for so in range(1, 6)) + ']')
ra.append('const CHO := [' + ',\n\t'.join('{' + ', '.join('"%s": %s' % (h, tr(TC[so][h])) for h in MAT) + '}' for so in range(1, 6)) + ']')
ra.append('const CHO_LOA := {' + ', '.join('"%s": %s' % (h, tr(TL[h])) for h in MAT) + '}')
ra.append('const DON := [' + ',\n\t'.join('{' + ', '.join('"%s": %s' % (h, TD[so][h]) for h in MAT) + '}' for so in range(1, 6)) + ']')
ra.append('const CUNG := {' + ', '.join('"%s": %s' % (h, TU[h]) for h in MAT) + '}')
open('chien_dau/tieu_nu_gan.gd', 'w', encoding='utf-8', newline='\n').write('\n'.join(ra) + '\n')
