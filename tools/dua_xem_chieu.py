"""Gop so do cac doan quay chieu (ui/cay_ky_nang/xem/<bo_hinh>.json, do tools/quay_xem_chieu.gd tao)
   thanh ui/cay_ky_nang/du_lieu_xem.gd.  py tools/dua_xem_chieu.py"""
import json, os
G = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\', '/')
X = G + '/ui/cay_ky_nang/xem/'
dong = []
for f in sorted(os.listdir(X)):
    if not f.endswith('.json'):
        continue
    d = json.load(open(X + f, encoding='utf8'))
    o = ', '.join('{n = %d, cot = %d, w = %d, h = %d, x = %d, y = %d}' % (d[k]['n'], d[k]['cot'], d[k]['w'], d[k]['h'], d[k]['x'], d[k]['y'])
                  for k in sorted(d, key=int))
    dong.append(f'\t"{f[:-5]}": [{o}],')
open(G + '/ui/cay_ky_nang/du_lieu_xem.gd', 'w', encoding='utf8', newline='\n').write(
    'extends RefCounted\n## Do tools/dua_xem_chieu.py tu tao. Doan quay that 5 chieu (nguoi + hieu ung, 30 hinh/giay) trong xem/<bo_hinh>_<so>.png:\n'
    '## n = so khung, cot = so khung moi hang, w x h = co khung (da vua khung xem), x, y = cho chan luc dau trong khung.\n\n'
    'const HINH_GIAY := 30.0\n\nconst XEM := {\n' + '\n'.join(dong) + '\n}\n')
print('xong', len(dong), 'nhan vat')
