"""Bật / tắt đánh thường 8 hướng: đổi công tắc chien_dau/cong_tac.gd và tấm đòn thẳng của 10 người (bản vẽ lại đúng hướng / bản cũ).
Cả hai bản cất ở gen_ai/don_moi/<nv>/cheo/tam_moi và tam_cu.   py -X utf8 tools/danh_8_huong.py bat|tat ; rồi nạp hình (Godot --headless --import)"""
import filecmp, os, re, shutil, sys, time
NV = ['kim_giao', 'kim_giao_nu', 'kim_kiem', 'kim_kiem_nam', 'moc_gay', 'moc_gay_nam', 'tho_riu', 'tho_riu_nu', 'moc_cung', 'moc_cung_nu']
DUOI = ['_combo.png', '_combo_khoi.png', '_combo.gd']; CT = 'chien_dau/cong_tac.gd'


def chep(a, b):
    for _ in range(20):                       # tệp có lúc bị khung xem thay đổi của ứng dụng giữ
        try: shutil.copyfile(a, b); break
        except OSError: time.sleep(1)
    assert filecmp.cmp(a, b, False), b


bat = {'bat': True, 'tat': False}[sys.argv[1]]; s = open(CT, encoding='utf8').read(); dang = 'DANH_8_HUONG := true' in s
if bat == dang: sys.exit('đã đúng trạng thái này rồi')
for n in NV:
    for d in DUOI:
        g = f'chien_dau/{n}{d}'; k = f'gen_ai/don_moi/{n}/cheo/'; cu, moi = k + ('tam_moi/' if dang else 'tam_cu/') + n + d, k + ('tam_moi/' if bat else 'tam_cu/') + n + d
        assert os.path.exists(moi), moi; os.makedirs(os.path.dirname(cu), exist_ok=True); chep(g, cu); chep(moi, g)       # cất bản đang dùng trước rồi mới đổi
open(CT, 'w', encoding='utf8', newline='\n').write(re.sub(r'DANH_8_HUONG := \w+', f'DANH_8_HUONG := {str(bat).lower()}', s)); print('đánh 8 hướng:', 'BẬT' if bat else 'TẮT')
