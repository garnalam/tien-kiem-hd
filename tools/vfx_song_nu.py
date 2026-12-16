"""Sóng JJJ Thủy trượng nữ. dinh_ngang, dinh_xuong, dinh_len (PixelLab) -> rút xuống (đảo ngược = dâng lên) + đổ ập rồi tan."""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
import vfx_thuy_jjj as v
O = v.O


def gen():
    J = []
    for h, chu in (('xuong', 'a symmetrical ocean wave with a white foam crest, seen from the front, rolling toward the viewer'), ('len', 'a symmetrical ocean wave seen from behind, rolling away from the viewer')):
        W = Image.new('RGBA', (192, 144)); W.paste(Image.open(f'{O}dinh_{h}.png').convert('RGBA'), (8, 14)); W.save(f'{O}d_{h}.png')
        J.append((v.gui(f'd_{h}.png', None, 12, 'the wave quickly sinks straight down into the ground line, getting lower and narrower toward its center, until only a small ripple of foam '
                        'in the middle is left and then nothing; water streaks flow the whole time; it does not move sideways, clean empty background', chu, huong={'xuong': 'south', 'len': 'north'}[h]), f'rut_{h}'))
        J.append((v.gui(f'd_{h}.png', None, 16, ('the foam crest curls over and crashes down ' + ('toward the viewer in front of the wave' if h == 'xuong' else 'on the far side of the wave, the hill of water collapses') +
                        ', bursting into a wide splash of white foam and blue water drops flying up, then the drops fall, the water spreads into a thin flat ring of ripples on the ground and fades away completely to nothing'),
                        chu, huong={'xuong': 'south', 'len': 'north'}[h]), f'do_{h}'))
    for j, ra in J: v.lay(j, ra, 12 if 'rut' in ra else 16)
    for h in ('xuong', 'len'):
        F = [Image.open(p).convert('RGBA') for k in ('rut', 'do') for p in sorted(glob.glob(f'{O}{k}_{h}/*.png'))]; W = Image.new('RGBA', (6 * 194, 5 * 146), (64, 78, 60, 255))
        for i, f in enumerate(F): W.alpha_composite(f, (i % 6 * 194, i // 6 * 146))
        W.resize((W.width * 8 // 5, W.height * 8 // 5), 0).save(f'C:/Users/itadori-tran/AppData/Local/Temp/claude/s/sk/song_{h}.png')



def gen_ngang():
    W = Image.new('RGBA', (192, 144)); W.paste(Image.open(f'{O}dinh_ngang.png').convert('RGBA'), (8, 14)); W.save(f'{O}d_ngang.png')
    chu = 'a big curling ocean wave with a white foam crest, seen from the side, rolling to the right'
    a = v.gui('d_ngang.png', None, 12, 'the wave quickly sinks straight down into the ground line, getting lower and narrower toward its center, until only a small ripple of foam '
              'in the middle is left and then nothing; water streaks flow the whole time; it does not move sideways, clean empty background', chu, huong='east')
    b = v.gui('d_ngang.png', None, 16, 'the foam crest curls over to the right and crashes down in front of the wave, bursting into a wide splash of white foam and blue water drops flying up, then the drops fall, '
              'the water spreads into a thin flat ring of ripples on the ground and fades away completely to nothing', chu, huong='east')
    v.lay(a, 'rut_ngang', 12); v.lay(b, 'do_ngang', 16); F = [Image.open(p).convert('RGBA') for k in ('rut', 'do') for p in sorted(glob.glob(f'{O}{k}_ngang/*.png'))]
    W = Image.new('RGBA', (6 * 194, 5 * 146), (64, 78, 60, 255))
    for i, f in enumerate(F): W.alpha_composite(f, (i % 6 * 194, i // 6 * 146))
    W.resize((W.width * 8 // 5, W.height * 8 // 5), 0).save('C:/Users/itadori-tran/AppData/Local/Temp/claude/s/sk/song_ngang.png')


def khung(h):
    """Chuỗi khung sóng đã chọn: (khung dâng, khung đổ). Lên: bỏ mấy khung bọt đổ ngược về phía người xem, thay bằng sóng thấp dần."""
    L = lambda k, i: Image.open(f'{O}{k}/{i:02d}.png').convert('RGBA')
    # a_len/a_tan (bản cũ, thảm nước dài) không dùng: lép và mép phải bị cắt phẳng
    len_ = [L(f'rut_{h}', i) for i in range(10, -1, -1)]
    return len_, [L(f'do_{h}', i) for i in range(1, 15)] if h != 'len' else [L('do_len', 1), L('rut_len', 2), L('rut_len', 4)] + [L('do_len', i) for i in range(6, 16)]



def tam():
    """chien_dau/thuy_truong_nu_song{,_xuong,_len}.png: 5x5 ô 192x144, 11 khung dâng rồi tới khung đổ (chien_dau/song_nu.gd)."""
    for h, s in (('ngang', ''), ('xuong', '_xuong'), ('len', '_len')):
        A, D = khung(h); W = Image.new('RGBA', (5 * 192, 5 * 144)); assert len(A) == 11; print(h, len(A), len(D))
        for i, f in enumerate(A + D): W.alpha_composite(f, (i % 5 * 192, i // 5 * 144))
        W.save(f'chien_dau/thuy_truong_nu_song{s}.png')


if __name__ == '__main__': globals()[sys.argv[1]]()
