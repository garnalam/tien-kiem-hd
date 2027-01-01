"""Gộp đỉnh trùng trong tệp .obj cho nhẹ, hình giữ nguyên từng mặt. Chạy sau khi dựng lại bản đồ, trước khi đẩy lên GitHub.
  python tools/gon_obj.py            các tệp .obj mới hoặc vừa sửa (theo git)
  python tools/gon_obj.py a.obj ...  đúng những tệp này
Đổi xong tự mở lại so từng mặt với bản gốc, khác một số là báo lỗi và không ghi đè."""
import os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor

LOAI = ('v', 'vt', 'vn')


def so(x):
    if '.' in x and 'e' not in x and 'E' not in x:
        x = x.rstrip('0').rstrip('.')
    return '0' if x in ('-0', '', '-') else x


def gon(nguon):
    gap = {k: {} for k in LOAI}         # dòng -> số thứ tự mới
    doi = {k: [0] for k in LOAI}        # số cũ -> số mới
    nho, ra = {}, []
    for d in nguon.split('\n'):
        o = d.split()
        if not o:
            continue
        k = o[0]
        if k in gap:
            s = k
            for x in o[1:]:
                y = nho.get(x)
                if y is None:
                    y = nho[x] = so(x)
                s += ' ' + y
            g = gap[k]
            n = g.get(s)
            if n is None:
                n = g[s] = len(g) + 1
                ra.append(s)
            doi[k].append(n)
        elif k == 'f':
            s = 'f'
            for goc in o[1:]:
                m = []
                for q, t in enumerate(goc.split('/')):
                    if t:
                        i, a = int(t), doi[LOAI[q]]
                        t = str(a[i if i > 0 else len(a) + i])
                    m.append(t)
                s += ' ' + '/'.join(m)
            ra.append(s)
        else:
            ra.append(d.rstrip())
    return '\n'.join(ra) + '\n'


def mat(chu):
    """Lần lượt từng góc của từng mặt, tính ra số thật."""
    b = {k: [None] for k in LOAI}
    for d in chu.split('\n'):
        o = d.split()
        if not o:
            continue
        if o[0] in b:
            b[o[0]].append(tuple(map(float, o[1:])))
        elif o[0] == 'f':
            for goc in o[1:]:
                yield tuple(b[LOAI[q]][int(t)] if t else None for q, t in enumerate(goc.split('/')))
            yield 'het'
        else:
            yield ' '.join(o)


def lam(p):
    with open(p, encoding='utf8', newline='') as f:
        a = f.read().replace('\r\n', '\n')
    cu = os.path.getsize(p)
    b = gon(a)
    if len(b) >= len(a) * 0.98:
        return p, cu, cu
    x, y = mat(a), mat(b)
    for u in x:
        if u != next(y, 'thieu'):
            raise SystemExit('LỆCH, không ghi: ' + p)
    if next(y, None) is not None:
        raise SystemExit('THỪA, không ghi: ' + p)
    with open(p + '.tmp', 'w', encoding='utf8', newline='\n') as f:
        f.write(b)
    os.replace(p + '.tmp', p)
    return p, cu, len(b)


if __name__ == '__main__':
    ds = sys.argv[1:] or sorted({x for x in subprocess.run(
        ['git', 'ls-files', '-o', '-m', '--exclude-standard', '-z', '*.obj'], capture_output=True).stdout.decode().split('\0')
        if x and os.path.isfile(x)})
    ds.sort(key=os.path.getsize)
    nang = [p for p in ds if os.path.getsize(p) > 8e6]      # tệp to làm từng cái cho khỏi đầy bộ nhớ
    nhe = [p for p in ds if os.path.getsize(p) <= 8e6]
    with ProcessPoolExecutor(4) as e:
        kq = list(e.map(lam, nhe, chunksize=4))
    kq += [lam(p) for p in nang]
    print(len(kq), 'tệp', round(sum(k[1] for k in kq) / 1e6, 1), 'MB ->', round(sum(k[2] for k in kq) / 1e6, 1), 'MB')
