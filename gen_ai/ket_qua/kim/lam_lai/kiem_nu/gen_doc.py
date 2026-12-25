# Kiếm nữ, hướng xuống / lên: vòng vàng nhìn chính diện. PIXELLAB_KHOA=2 python .../gen_doc.py
import sys; sys.path[:0] = ['tools', 'gen_ai/ket_qua/kim/lam_lai/kiem_nu']
from gen_sang import *
if __name__ == '__main__':
    U = ai.tai_len(R + 'vet/k_vong.png'); D = 'Turn this ornate engraved gold ring to face the viewer: the SAME ring seen straight from the front as one perfectly round large hoop, centred, almost as tall as the picture, thin band about one twelfth of its width, engraved gold band with white-hot outer edge and pale silver violet inner edge, same colours and same engraving, evenly thick all around. The inside of the hoop is empty flat black. Flat pure black #000000 background, nothing else. Crisp detailed pixel art.'
    with ThreadPoolExecutor(4) as ex: list(ex.map(lambda s: job('edit_image_pro_flash', dict(image_url=U, description=D, no_background=False, seed=s), f'{R}vet/t_vongd_{s}_' + '{}.png'), (1, 2, 3, 4)))
