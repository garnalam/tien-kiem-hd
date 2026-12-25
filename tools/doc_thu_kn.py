"""Tóm tắt kết quả kiểm chiêu trong game (tools/thu_kiem_nu.sh). python tools/doc_thu_kn.py <thư mục>"""
import re, glob, sys
from collections import defaultdict
L = [l for p in sorted(glob.glob(sys.argv[1] + '/thu?_?.txt')) for l in open(p, encoding='utf8', errors='replace') if l.startswith('chiêu')]; xau = 0; T = defaultdict(list)
for l in L:
    so, ca, h = re.match(r'chiêu (\d) (\w+) (\w+)', l).groups(); hp = [int(v) for v in re.search(r'mất máu \[(.*?)\]', l)[1].split(',') if v.strip()]; s = {k: int(re.search(k + r' (\d+)', l)[1]) for k in ('còn bị mang', 'còn lơ lửng', 'nghiêng', 'mặt nạ', 'sót')}
    loi = [k for k, v in s.items() if v] + ([] if 'trong bản đồ true' in l and re.search(' tt [04] ', l) and 'nắng 0.42' in l and 'tối {  }' in l else ['bản đồ/trạng thái/trời'])
    if loi: xau += 1; print('LỖI', so, ca, h, loi)
    T[(so, ca)].append(f"{h}: máu {hp} đi {re.search(r'anh đi (.*?) tt', l)[1]} xa {re.search(r'xa nhất ([\d.]+)', l)[1]}")
for k, v in sorted(T.items()): print(*k, '|', ' | '.join(v))
ma = defaultdict(int)
for p in glob.glob(sys.argv[1] + '/*.txt'):
    for l in open(p, encoding='utf8', errors='replace'):
        if 'SCRIPT ERROR' in l or 'Parse Error' in l: ma[l.strip()] += 1
for l, n in ma.items(): print('LỖI MÃ', n, 'lần:', l)
print(len(L), 'ca, lỗi', xau, '| lỗi mã', sum(ma.values()))
