"""Hiệu ứng chiêu 5 phi tiêu nữ Vạn Thiên Kiếp Hỏa (bảng 5 chiêu đã chốt). gen_ai/ket_qua/hoa/kiep_hoa/. Không tự vẽ: khung create_image_pro, chuyển động animate_image (vfx_hai_trieu.dong).
   PIXELLAB_KHOA=2 python tools/vfx_kiep_hoa.py khung [ten,...] [seed,...] [anh_mau.png]   |   dong ten:anh.png[:cuoi.png] ...
st_ngang / st_truoc / st_sau: sư tử lửa bờm mặt trời đang chạy (nhìn ngang, chạy về phía người xem, chạy ra xa); MẶT UY NGHI, trẻ, mõm khép, không già không dữ (user dặn 22/12);
st_gam: sư tử chồm lên ngẩng đầu gầm lên trời; bao: một khúc tường bão cát lửa cuộn."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v; from concurrent.futures import ThreadPoolExecutor
ai = v.ai; v.K = K = 'gen_ai/ket_qua/hoa/kiep_hoa/'; os.makedirs(K, exist_ok=True)
Y = (' Exquisite highly detailed pixel art game sprite, majestic and elegant, colors of fire: white-hot gold highlights, bright yellow, vivid orange, deep red, dark red-brown outline, crisp pixels, strong contrast, '
     'transparent background, nothing else: no person, no weapon, no text. Whole body inside the picture with empty margin, nothing cut off.')
MAT = (' Its face is young, noble and majestic: calm dignified expression, mouth closed, proud golden eyes looking ahead, smooth elegant face, a young lion in its prime, not old, not angry, no wrinkles, no bared fangs.')
T = {'st_ngang': (256, 192, 'Side view of a majestic lion made of living fire running at full gallop to the right: powerful elegant body of glowing orange-gold flame, a great flowing mane like the blazing sun with rays of fire, long tail ending in a flame, embers trailing behind.' + MAT),
     'st_truoc': (192, 192, 'Front view of the same majestic lion made of living fire galloping straight toward the viewer: chest and front legs reaching forward, great blazing sun mane framing the face, embers trailing.' + MAT),
     'st_sau': (192, 192, 'Back view of the same majestic lion made of living fire galloping straight away from the viewer: hind legs pushing off, the back of the great blazing sun mane, flaming tail, embers trailing.'),
     'st_gam': (256, 256, 'Side view of the same majestic lion made of living fire rearing up on its hind legs, head raised high to the sky in a proud majestic roar, the great sun mane flaring wide like a blazing sun, front paws up.' + ' Its face is young, noble and majestic, a proud regal roar toward the sky, not old, not savage.'),
     # 22/12 user: "nhân hóa thần thánh tí, con vật không phù hợp" -> 4 kiểu thần sư cho user chọn
     'than_a': (256, 192, 'Side view of a divine sun lion god running to the right: a blazing golden sun disc halo floating behind its head, an ornate golden crown-like headpiece with a red jewel on the forehead, engraved golden armor bands on its chest and legs, a great mane of living fire, a noble dignified face with wise, almost human expressive golden eyes, mouth closed, sacred and majestic like a temple deity.'),
     'than_b': (256, 192, 'Side view of a celestial guardian lion deity in East Asian temple style running to the right: a mane of fire curled into elegant ornamental swirl patterns, a golden collar with small bells, flowing red silk ribbons, little auspicious cloud-flames under its paws, a noble dignified face with wise, almost human expressive eyes, mouth closed, sacred and majestic.'),
     'than_c': (256, 192, 'Side view of a lion war-god running to the right: wearing ornate golden ceremonial armor with a sun emblem on the chest and shoulder plates, a long flowing sash of fire streaming behind, a great blazing sun mane, a proud noble face with wise, almost human expressive eyes, mouth closed, regal and sacred.'),
     'than_d': (192, 256, 'A lion-headed fire deity warrior running to the right on two legs like a man: a powerful noble humanoid body in golden ornate armor, the head of a majestic lion with a great blazing sun mane, a noble dignified face with wise expressive eyes, mouth closed, a cape of fire streaming behind, sacred and majestic.'),
     # user chọn A 22/12 (bản than_a_2 làm mẫu): nhìn trước, nhìn sau, gầm
     'ta_truoc': (192, 192, 'Front view of this exact divine sun lion god galloping straight toward the viewer: golden sun disc halo behind its head, ornate golden crown headpiece with a red jewel on the forehead, golden armor bands on chest and legs, great mane of living fire, noble dignified face with wise golden eyes, mouth closed.'),
     'ta_sau': (192, 192, 'Back view of this exact divine sun lion god galloping straight away from the viewer: the golden sun disc halo behind its head seen from behind, the back of the great fire mane, golden armor bands on its legs, flaming tail.'),
     'ta_gam': (256, 256, 'Side view of this exact divine sun lion god rearing up on its hind legs, head raised high to the sky in a proud majestic roar, the golden sun disc halo blazing bright behind its head, ornate golden crown and red forehead jewel, golden armor bands, great fire mane flaring like the sun. Noble young regal face, a dignified roar to the heavens, not savage, not old.'),
     # 22/12 user: tường bão kiểu cụm mây cam không khớp bảng phác -> làm lại đúng bao_cat_0 của bảng phác (cát vàng cuộn hoa văn mây xoắn)
     'xoan': (256, 192, 'A towering mass of burning sandstorm drawn in ornate East Asian cloud-scroll style: billowing golden sand clouds curling into many elegant spiral swirl patterns, pale gold, amber and light ochre, bright orange flames licking along its base and edges, embers floating. Its edges are soft and ragged and fade out; the whole mass fits inside the picture with empty margin on every side.'),
     'bao': (256, 192, 'A section of a towering wall of burning sandstorm: thick billowing clouds of golden sand and dark smoke rolling upward, glowing embers and small flames inside, ragged soft edges, the bottom spreading on the ground')}
v.DONG.update({
    'ngang': (8, 'The divine fire lion gallops in place, its sun halo and golden ornaments staying on it: a full smooth running cycle, legs stretching and gathering, the sun mane and tail of fire stream back, embers fly. Seamless loop.'),
    'truoc': (8, 'The fire lion gallops toward the viewer in place: a full smooth running cycle, the sun mane bounces and flares, embers fly. Seamless loop.'),
    'sau': (8, 'The fire lion gallops away from the viewer in place: a full smooth running cycle, hind legs pushing, flaming tail sways, embers fly. Seamless loop.'),
    'gam': (8, 'The fire lion rears higher and roars proudly to the sky: the sun mane flares wider and brighter with rays of fire, flames rise from its body, then it holds the majestic pose.'),
    'tan': (8, 'The fire lion dissolves from the tail to the head into thousands of glowing embers and golden sand grains that drift upward and fade away.'),
    'xoan2': (8, 'The burning sandstorm churns in place: its golden cloud-scroll swirls keep curling and rolling upward, spirals turn, flames flicker along the base, embers drift. Seamless loop.'),
    'xoan3': (8, 'The burning sandstorm churns in place: its golden cloud-scroll swirls keep curling and rolling upward, spirals turn, flames flicker along the base, embers drift. Seamless loop.'),
    'ranh': (8, 'The ribbon of fire on the ground burns and flows: flames ripple along its length from one end to the other, embers rise. Seamless loop.'),
    'bao3': (8, 'The wall of burning sandstorm churns: thick clouds of golden sand and smoke keep rolling and billowing upward, embers swirl inside. Seamless loop.'),
    'bao': (8, 'The wall of burning sandstorm churns: thick clouds of golden sand and smoke keep rolling and billowing upward, embers swirl inside. Seamless loop.')})


def mot(a):
    t, s, mau = a; w, h, d = T[t]
    ref = [{'url': ai.tai_len(mau), 'usage': 'this is the exact same fire lion: keep its design, colors, mane and noble face, only change the viewing angle and pose' if t[:2] in ('st', 'ta', 'th') else 'copy this exact style, colors and swirl patterns'}] if mau else \
          [{'url': ai.tai_len('gen_ai/ket_qua/hoa/rong_thuc/p_chom_1_0.png'), 'usage': 'only the pixel art rendering style: dark outlines, glowing orange-red-gold fire shading; do not draw this dragon'}]
    q = dict(description=d + Y, width=w, height=h, no_background=True, seed=s, reference_images=ref)
    r = ai.mcp('create_image_pro', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(t, r[:300]); return
    ai.cho_xong(m.group(1), f'{K}p_{t}_{s}_' + '{}.png', 1); print(t, s, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(T); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else (1, 2); mau = sys.argv[4] if len(sys.argv) > 4 else None
        with ThreadPoolExecutor(14) as ex: list(ex.map(mot, [(t, s, mau) for t in ts for s in bs]))
    else:
        with ThreadPoolExecutor(10) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
