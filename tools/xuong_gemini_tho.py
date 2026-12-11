"""Từ khung xương các tư thế Gemini (ước lượng bằng PixelLab estimate_custom_skeleton) nội suy thành chuỗi
khung xương cho animate_with_skeleton_v3.
  python tools/xuong_gemini_tho.py <file json xương> <lịch> [sửa khung đầu: rut]
lịch: các số thực, mỗi số là vị trí trong dãy tư thế Gemini (1 = tư thế đầu, 1.5 = giữa tư thế 1 và 2 ...).
In ra JSON danh sách khung."""
import json
import sys


def lerp(a, b, t):
    out = []
    for ja, jb in zip(a, b):
        assert ja['label'] == jb['label']
        out.append({'label': ja['label'], 'x': round(ja['x'] + (jb['x'] - ja['x']) * t, 4),
                    'y': round(ja['y'] + (jb['y'] - ja['y']) * t, 4),
                    'z_index': (ja if t < 0.5 else jb)['z_index']})
    return out


def dat(f, label, x, y, z=None):
    for j in f:
        if j['label'] == label:
            j['x'], j['y'] = x, y
            if z is not None:
                j['z_index'] = z


def main():
    d = json.load(open(sys.argv[1], encoding='utf-8'))
    fr = d['frames']
    lich = [float(x) for x in sys.argv[2].split(',')]
    if len(sys.argv) > 3 and sys.argv[3] == 'rut':
        # tư thế 1: hai tay vươn lên nắm chuôi đao sau vai (AI ước lượng tay sai)
        # tư thế 1: hai tay vươn lên nắm chuôi đao ngay trên vai; lưỡi còn trong bao, chéo sau lưng
        f = fr[1]
        g = {j['label']: (j['x'], j['y']) for j in f}
        ns, fs = g['near_shoulder'], g['far_shoulder']
        dat(f, 'near_elbow', ns[0] - 0.045, ns[1] + 0.005)
        dat(f, 'near_wrist', ns[0] - 0.03, ns[1] - 0.045)
        dat(f, 'far_elbow', fs[0] + 0.045, fs[1] + 0.005)
        dat(f, 'far_wrist', fs[0] + 0.03, fs[1] - 0.045)
        dat(f, 'near_saber_mid', ns[0] + 0.02, ns[1] + 0.03, 0)
        dat(f, 'near_saber_tip', fs[0] + 0.01, ns[1] + 0.12, 0)
        dat(f, 'far_saber_mid', fs[0] - 0.02, fs[1] + 0.03, 0)
        dat(f, 'far_saber_tip', ns[0] - 0.01, fs[1] + 0.12, 0)
    out = []
    for ja, jb in zip(a, b):
        assert ja['label'] == jb['label']
        out.append({'label': ja['label'], 'x': round(ja['x'] + (jb['x'] - ja['x']) * t, 4),
                    'y': round(ja['y'] + (jb['y'] - ja['y']) * t, 4),
                    'z_index': (ja if t < 0.5 else jb)['z_index']})
    return out


def dat(f, label, x, y, z=None):
    for j in f:
        if j['label'] == label:
            j['x'], j['y'] = x, y
            if z is not None:
                j['z_index'] = z


def main():
    d = json.load(open(sys.argv[1], encoding='utf-8'))
    fr = d['frames']
    lich = [float(x) for x in sys.argv[2].split(',')]
    if len(sys.argv) > 3 and sys.argv[3] == 'rut':
        # tư thế 1: hai tay vươn lên nắm chuôi đao sau vai (AI ước lượng tay sai)
        f = fr[1]
        g = {j['label']: j for j in f}
        ha, hb = g['scabbard_a_hilt'], g['scabbard_b_hilt']
        dat(f, 'near_wrist', ha['x'] - 0.012, ha['y'] + 0.05)
        dat(f, 'far_wrist', hb['x'] + 0.004, hb['y'] + 0.05)
        dat(f, 'near_elbow', g['near_shoulder']['x'] - 0.04, g['near_shoulder']['y'] - 0.01)
        dat(f, 'far_elbow', g['far_shoulder']['x'] + 0.04, g['far_shoulder']['y'] - 0.01)
        # đao còn trong bao: dọc theo bao
        dat(f, 'near_saber_mid', g['scabbard_a_mid']['x'], g['scabbard_a_mid']['y'])
        dat(f, 'near_saber_tip', g['scabbard_a_tip']['x'], g['scabbard_a_tip']['y'])
        dat(f, 'far_saber_mid', (hb['x'] + g['scabbard_b_tip']['x']) / 2, (hb['y'] + g['scabbard_b_tip']['y']) / 2)
        dat(f, 'far_saber_tip', g['scabbard_b_tip']['x'], g['scabbard_b_tip']['y'])
    out = []
    for p in lich:
        i = int(p)
        t = p - i
        if t < 1e-6 or i + 1 >= len(fr):
            out.append(lerp(fr[i], fr[i], 0))
        else:
            out.append(lerp(fr[i], fr[i + 1], t))
    print(json.dumps(out, separators=(',', ':')))


if __name__ == '__main__':
    main()
