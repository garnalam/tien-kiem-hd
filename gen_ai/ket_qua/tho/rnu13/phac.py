# Phác 3 ý mới chiêu 5 rìu nữ (user 24/12 bỏ hẳn Khai Thiên). Nền = map thật + dáng người thật (đúng trang phục, kn5/g_*), AI chỉ vẽ thêm hiệu ứng (edit_image_pro_flash 256x172, 9 lượt/cảnh).
# PIXELLAB_KHOA=2 python gen_ai/ket_qua/tho/rnu13/phac.py nen | ve [ten[:seed]..]
import sys; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2']
from phac_riu_nu_khai2 import *
from phac_riu_nu_khai2 import _k
from giap import job
import cuoi_ngua_ai as ai
R13 = 'gen_ai/ket_qua/tho/rnu13/'; X0, Y0 = 384, 250      # khung 512x344 của màn 1280x720, thu đôi còn 256x172
# ten: (dáng cô, x, cao), (dáng địch, x, cao)
B = {'a1': (((GD, 16), 540, 0), ((FD, 14), 752, 0)), 'a2': (((GK, 26), 520, 0), ((FD, 33), 770, 0)), 'a3': (((GK, 18), 540, 0), ((FB, 8), 780, 40)),
     'b1': (((GD, 21), 520, 0), ((FD, 5), 780, 0)), 'b2': (((GC, 8), 540, 76), ((FD, 33), 800, 0)), 'b3': (((GD, 5), 600, 60), ((FB, 8), 800, 30)),
     'c1': (((GD, 31), 540, 0), ((FD, 14), 752, 0)), 'c2': (((GC, 7), 540, 0), ((FD, 5), 760, 0)), 'c3': (((GK, 18), 530, 0), ((FB, 9), 800, 40))}
W1 = 'the axe woman on the left and the red swordsman on the right'
G = (' Keep the stone courtyard, the buildings and lanterns, and both fighters (' + W1 + ') exactly where they are, with exactly the same pose, size, face, hair and clothes. Only ADD the skill effect described. The effect is huge, dense, saturated, high contrast, with weight and power, '
     'crisp hand-made pixel art of a top quality action RPG; it lies on the ground plane and around the fighters inside the courtyard, never replaces the whole scene. No dust, no dirt, no rubble, no text, no letters, no interface.')
T = {'a1': 'The big blade of her battle axe BURSTS APART into about sixty large sharp curved golden blade shards (polished gold, white-hot edges, deep crimson lacquer backs) that fly forward out of the axe head and stream past the red swordsman on both sides; only the wooden shaft with a glowing golden core stays in her hands.',
     'a2': 'REMOVE the whole axe head (blade, spikes and gold ornament) completely, only the bare wooden shaft remains in her hands. From the tip of her shaft flows a COLOSSAL whip-like river made of hundreds of sharp golden blade shards (polished gold, white-hot edges, deep crimson backs), as thick as a person, sweeping in one enormous S-shaped curve across the courtyard, behind her, up above and around the red swordsman, who is parrying sparks off with his sword.',
     'a3': 'All the golden blade shards have flown back and locked together into ONE GIGANTIC axe blade of interlocking gold plates with glowing white-hot seams and crimson lacquer, five times bigger than a person, still attached to the shaft in her hands; it cuts straight through where the red swordsman is and throws him back; last loose shards are still snapping into place, a thick golden crimson slash trail behind it.',
     'b1': 'Where her axe blade touches the pavement the STONE FLOOR ITSELF starts to move like water: the pavement tiles are bent into three big smooth concentric ground ripples rolling out toward the right, the joints between the tiles glow with bright molten gold light, the red swordsman loses his footing. The tiles stay clean and whole.',
     'b2': 'The STONE FLOOR ITSELF has risen into one COLOSSAL smooth tidal wave made of the same clean pavement tiles, curling to the right like a great ocean wave about twice as high as a person, its crest is right under her feet, well below the top edge of the picture, bright molten gold light glowing in all the joints between the tiles and along its crest; the whole axe woman, head included, is fully visible, running on top of the crest, riding it toward the red swordsman who looks up from below.',
     'b3': 'The COLOSSAL tidal wave made of clean pavement tiles, with molten gold light in all the joints, crashes down to the right with the axe woman on it; the crest breaks over the red swordsman into a great fan of golden light and flying square paving tiles, the floor around still rolling in glowing ripples.',
     'c1': 'Around both fighters a HUGE round revolving lantern of light rises from the ground: a wide low ring wall of glowing warm red and gold translucent paper panels with ornate gold frames, about twice as high as a person, standing on the courtyard floor behind and beside the fighters, open at the front; black paper-cut silhouettes of galloping cavalry with long banners run along the glowing panels.',
     'c2': 'The black paper-cut SHADOW CAVALRY has leapt out of a huge glowing red and gold round paper lantern ring that stands on the ground behind the fighters: six galloping shadow riders with golden glowing outlines, long halberds and streaming banners charge along with the axe woman toward the red swordsman in one sweeping curve around the courtyard, trailing red and gold light.',
     'c3': 'All the black shadow riders with golden glowing outlines merge into the swing of her axe: ONE GIANT black paper-cut silhouette of a mounted general with a golden glowing outline, four times taller than a person, rises behind her and swings a giant shadow halberd in exactly the same direction as her axe, smashing the red swordsman away; torn glowing red and gold paper lantern panels and long streaks fly apart.'}


def nen(t):
    (n, xn, zn), (d, xd, zd) = B[t]; P = nen_map().copy(); bong_dat(P, xn, zn); bong_dat(P, xd, zd); a = ImageOps.mirror(tach(*d)[0]); dan(P, a, xd - 2 * (a.width - 105), GY - zd - 416); dan(P, dang(*n), xn - 208, GY - zn - 416)
    P.convert('RGB').crop((X0, Y0, X0 + 512, Y0 + 344)).resize((256, 172), Image.NEAREST).save(f'{R13}nen_{t}.png')
def ve(v): t, s = (v.split(':') + ['1'])[:2]; job('edit_image_pro_flash', dict(image_url=ai.tai_len(f'{R13}nen_{t}.png'), description=(T[t] + G)[:2000], no_background=False, seed=int(s)), f'{R13}{t}_{s}_' + '{}.png')


if __name__ == '__main__':
    if sys.argv[1] == 'nen':
        for t in B: nen(t)
    else:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(9) as ex: list(ex.map(ve, sys.argv[2:] or T))
