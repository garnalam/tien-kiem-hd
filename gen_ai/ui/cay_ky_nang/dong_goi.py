"""Gop demo_nguon.html + anh + phong chu thanh mot tep demo_cay_ky_nang.html mo dau cung chay.
   python gen_ai/ui/cay_ky_nang/dong_goi.py   (hinh 10 phai: tools/cat_cay_ky_nang.ps1)"""
import base64, glob, json, os
R = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/') + '/'
b64 = lambda p: base64.b64encode(open(R + p, 'rb').read()).decode()
s = open(R + 'demo_nguon.html', encoding='utf8').read()
ds = ['do_moi/%s.png' % t for t in ('nen', 'khung', 'ky_hieu')]
ds += ['do_moi/an_mo_%02d.png' % i for i in range(17)] + ['do_moi/%s_dong_%02d.png' % (k, i) for k in ('ak', 'kt') for i in range(9)]
ds += ['../../../chien_dau/kim_kiem_%skn%d.png' % (g, i) for g in ('nam_', '') for i in range(1, 6)]
ds += sorted('do_moi/phai/' + os.path.basename(f) for k in ('o_*.png', 'mua_*.png', 'dong_*_[1-8].png', 'nen_*.png', 'tranh_*.jpg') for f in glob.glob(R + 'do_moi/phai/' + k))
anh = {p: 'data:image/%s;base64,' % ('jpeg' if p.endswith('jpg') else 'png') + b64(p) for p in ds}
PHONG = '../../../ui/phong_chu/ark_pixel_12.ttf'
MUA = '<script src="do_moi/phai/phai.js"></script>'
assert PHONG in s and MUA in s and 'const I={};' in s
s = s.replace(PHONG, 'data:font/ttf;base64,' + b64(PHONG)).replace(MUA, '<script>' + open(R + 'do_moi/phai/phai.js', encoding='utf8').read() + '</script>')
s = s.replace('const I={};', 'const GOI=' + json.dumps(anh) + ';for(const k in SRC)SRC[k]=GOI[SRC[k]]||SRC[k];\nconst I={};', 1)
open(R + 'demo_cay_ky_nang.html', 'w', encoding='utf8', newline='\n').write(s)
print(len(ds), 'anh,', round(len(s) / 1e6, 1), 'MB')
