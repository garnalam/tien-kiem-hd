"""Đưa hiệu ứng chiêu K (PixelLab vfx_workbench, tải về gen_ai/ket_qua/<he>/vfx_k/*.png + .json) vào game:
xếp khung thành lưới 4 cột -> chien_dau/<ten>.png; hiệu ứng bay/đâm theo hướng thì thêm bản xoay sẵn
<ten>_len (mũi chỉ lên màn hình) và <ten>_xuong (mũi chỉ xuống), giống tools/vfx_dan_tranh.py.

  python tools/vfx_k_he.py          (ở thư mục project)
"""
import json
import os

from PIL import Image

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
COT = 4
# (tệp nguồn trong gen_ai/ket_qua/..., tên trong chien_dau, có bản xoay không)
DS = [
    ('kim/vfx_k/kim-giao-k-bong-giao-ao', 'kim_giao_k_ao', True),
    ('kim/vfx_k/kim-giao-k-giao-vang-bay', 'kim_giao_k_giao', True),
    ('kim/vfx_k/kim-giao-k-no-vang', 'kim_giao_k_no', False),
    ('kim/vfx_k/kim-kiem-k-phi-kiem-nho', 'kim_kiem_k_phi', False),
    ('moc/vfx_k/moc-cung-k-gai-no', 'moc_cung_k_gai', False),
    ('moc/vfx_k/moc-cung-k-ten-xanh-khong-lo', 'moc_cung_k_ten', False),
    ('moc/vfx_k/moc-cung-k-day-leo-troi', 'moc_cung_k_day', False),
    ('moc/vfx_k/moc-gay-k-re-cay-troi', 'moc_gay_k_re', False),
    ('moc/vfx_k/moc-gay-k-cot-sang-xanh', 'moc_gay_k_cot', False),
    ('thuy/vfx_k/thuy-truong-k-bong-nuoc-nhot', 'thuy_truong_k_bong', False),
    ('thuy/vfx_k/thuy-truong-k-bong-nuoc-vo', 'thuy_truong_k_vo', False),
    ('thuy/vfx_k/thuy-truong-jj-cau-nuoc-bay', 'thuy_truong_jj_cau', True),
    ('thuy/vfx_k/thuy-quat-k-bang-phong-toan', 'thuy_quat_k_loc', False),
    ('thuy/vfx_k/thuy-quat-k-bang-vo', 'thuy_quat_k_vo', False),
    ('hoa/vfx_k/hoa-dai-dao-k-cot-lua', 'hoa_dai_dao_k_cot', False),
    ('hoa/vfx_k/hoa-tieu-k-vong-lua', 'hoa_tieu_k_vong', False),
    ('tho/vfx_k/tho-riu-k-coc-da-nut-vang', 'tho_riu_k_coc', False),
]


def khung(nguon):
    M = json.load(open(f'{GOC}/gen_ai/ket_qua/{nguon}.json'))
    S = Image.open(f'{GOC}/gen_ai/ket_qua/{nguon}.png').convert('RGBA')
    fs = M['frames'] if isinstance(M['frames'], list) else list(M['frames'].values())
    return [S.crop((f['frame']['x'], f['frame']['y'], f['frame']['x'] + f['frame']['w'], f['frame']['y'] + f['frame']['h']))
            for f in fs]


def luoi(fs, ra):
    w, h = fs[0].size
    hang = (len(fs) + COT - 1) // COT
    o = Image.new('RGBA', (w * COT, h * hang))
    for i, f in enumerate(fs):
        o.paste(f, ((i % COT) * w, (i // COT) * h))
    o.save(f'{GOC}/chien_dau/{ra}.png')
    print(ra, len(fs), 'khung', f'{w}x{h}', 'luoi', COT, hang)


for nguon, ra, xoay in DS:
    fs = khung(nguon)
    luoi(fs, ra)
    if xoay:
        luoi([f.transpose(Image.ROTATE_90) for f in fs], ra + '_len')
        luoi([f.transpose(Image.ROTATE_270) for f in fs], ra + '_xuong')
