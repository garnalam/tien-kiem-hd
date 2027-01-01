"""So du lieu ban do cua ban goc voi ban dong goi (hai tep do tools/_so_dong_goi.gd ghi). Lech thi in ra va bao loi.
   python tools/so_dong_goi.py <goc.txt> <goi.txt>"""
import sys, collections
sys.stdout.reconfigure(encoding='utf8')
def doc(f): return {tuple(d.split('|', 3)[:3]): d.rstrip('\n').split('|', 3)[-1] for d in open(f, encoding='utf8')}
a, b = doc(sys.argv[1]), doc(sys.argv[2]); mat = [k for k in a if k not in b]; doi = [k for k in a if k in b and a[k] != b[k]]
print(f'{len(a)} thuoc tinh, mat {len(mat)}, khac {len(doi)}')
for n, ds in (('MAT', mat), ('KHAC', doi)):
    if ds: print(n, collections.Counter(k[2] for k in ds).most_common(12)); [print('  ', *k) for k in ds[:5]]
sys.exit(1 if mat or doi or not a else 0)
