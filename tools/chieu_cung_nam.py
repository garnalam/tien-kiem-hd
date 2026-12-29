"""5 chiêu (phím 1-5) của Mộc cung nam: gen chuyển động rồi chọn khung.
   python tools/chieu_cung_nam.py gen kn1_truy_hon a,b [west,south,north] [1,2,3]   -> gen_ai/don_moi/moc_cung/<don>/doan/<doan>/<huong>_<ban>/NN.png
   python tools/chieu_cung_nam.py kn1_truy_hon                                      -> .../lan30/<east|south|north>/NN.png
1. Truy Hồn Tiễn (kn1_truy_hon): bật lùi, trượt về thế tấn thấp, nín một nhịp rồi buông tên; mũi tên hóa bạch lang quàng lụa ngọc lướt qua cả hàng, nhảy
   qua vòng trăng bút lông rồi tan thành lá trúc (gen_ai/ket_qua/moc/soi_nha; soi_gio nhỏ quá, soi_manh hầm hố quá: bỏ). JJJ là quỳ bắn, K là bắn lên trời.
2. Liên Châu Tiễn (kn2_lien_chau): bắn nhanh 5 mũi, mỗi mũi để lại một viên ngọc; xoay một vòng, đứng một chân kiểu hạc (dáng hacB) bắn mũi cuối xâu cả
   chuỗi bằng sợi lụa gió, từng viên nở thành hoa ngọc lan, viên cuối nở đóa lớn (gen_ai/ket_qua/moc/lien_chau).
3. Trúc Lâm Tiễn (kn3_truc_lam; tên cũ Phá Lâm Tiễn trùng K): xoay cung nằm ngang, quét chân hạ thấp (dáng quatA), bắn 3 mũi tỏa quạt; chỗ tên cắm mọc
   trúc lan thành vòng vây địch, gió lá xoáy trong vòng rồi cả trận trúc vỡ thành lá (gen_ai/ket_qua/moc/truc_lam: nho1_*, nho5_*, gio_xoay).
4. Linh Lộc Tiễn (kn4_linh_loc; thay Lạc Nhạn Xạ vì giáo nữ đã dùng nhạn): nhún, nhảy lên không bắn chúc xuống (dáng khongB, độ cao do mã cộng); tên cắm
   đất, hươu trắng gạc hoa lướt từ trên cao xuống đúng chỗ đó, đáp rồi gõ móng: hai đợt vòng gió, hoa cỏ lan ra (gen_ai/ket_qua/moc/linh_loc: *_bay/_dap/_roi1, hoa0/3).
5. Vạn Tiễn Xuyên Vân (kn5_van_tien): nâng cung ngang qua đầu như dâng lễ (dangcA), cung thần khổng lồ bằng cành hoa trắng hiện ra quanh người; mở tấn giương cung (cangC), cung
   thần giương theo; buông: 110 mũi tên ngọc xuyên thủng mây, cắm kín đất, mũi lớn cuối cùng nổ thành hoa mây (gen_ai/ket_qua/moc/van_tien). K bắn lên trời, chiêu này bắn ngang.
Góc ngang gen bằng hướng west (thấy trọn mặt) rồi lật lại thành east. Khung 176, chân (88, 144)."""
import os, re, sys, json, time
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
import cung_nhin as cn
G = 'gen_ai/don_moi/moc_cung/'; O, DX, DY = 176, 32, 44
SACH = ('The bow stays in the left hand, same size and shape, only its string moves. No flying arrow, no trail, no glow, no sparks, no dust.')
YEN = 'The left arm, the bow, the head and the legs do not move at all and never change; he never turns and never lowers the bow. Only small things move: '
# (đòn, đoạn): (dáng đầu, dáng cuối, số khung, [lời tả])
DOAN = {('kn1_truy_hon', 'a'): ('ngamB', 'tanA', 12, [
            'Keeping the bow at full draw and aimed, he springs lightly backward, both feet leave the ground, knees tucked, cape flying up, then he lands and slides down into a very low wide stance, rear leg stretched far behind.',
            'Keeping the bow drawn and aimed he bends his knees, hops back off the ground in one quick low jump, the cape billows, and he lands softly in a deep wide lunge.']),
        ('kn1_truy_hon', 'b'): ('tanA', 'ngamB', 16, [
            'In the low wide stance he holds the full draw completely still for a moment; then he releases: the string snaps straight, the arrow is gone, the right hand is flung open behind his ear, the cape is blown back hard; he stays low watching his target; then he rises to standing, puts a new arrow on the string and draws back to full draw.',
            'He releases the arrow from the low wide stance with strong recoil: the string snaps straight, the arrow is gone, his right arm swings back open, cape and hair blown backward; he keeps this low pose for a while, eyes on the target; then he stands up calmly, nocks a new arrow and draws again.']),
        # chiêu 2: a = một phát bắn nhanh (lặp 5 lần), b = xoay người rồi đứng một chân kiểu hạc, c = buông mũi cuối, hạ chân
        ('kn2_lien_chau', 'a'): ('ngamB', 'ngamB', 8, [
            'One very fast shot: the string snaps straight and the arrow is gone, the right hand flicks open, at once puts a new arrow on the string and pulls back to the cheek. The front foot slides a small step, cape and ponytail bounce lightly.',
            'Rapid fire: he releases, the string snaps straight, the body sways lightly, the right hand at once draws the next arrow back to the cheek; knees bend and straighten in a light rhythm, cape swinging.']),
        ('kn2_lien_chau', 'b'): ('ngamB', 'hacB', 12, [
            'He lowers the bow a little, makes one quick full graceful spin on one foot, cape and ponytail whirling out around him like a wheel, and comes out of the spin standing tall on one leg with the other knee raised, bow at full draw again.',
            'One smooth full turn on the spot like a dancer, the green cape opening in a wide circle, then he stops balanced on one straight leg, other knee lifted, aiming at full draw.']),
        ('kn2_lien_chau', 'c'): ('hacB', 'ngamB', 16, [
            'Balanced on one leg he holds the full draw completely still for a moment; then he releases: the string snaps straight, the arrow is gone, the right hand opens gracefully behind his ear, the cape is blown back; he stays balanced on one leg watching the arrow; then he sets the foot down, puts a new arrow on the string and draws.',
            'Standing on one leg he releases the arrow: the string snaps straight, the right arm extends back elegantly, cape and hair stream backward; he keeps this one-legged pose for a while; then he calmly lowers the foot, nocks a new arrow and draws again.']),
        # chiêu 3: a = xoay cung từ đứng sang nằm ngang, quét chân hạ người; b = bắn 3 mũi một lúc, giữ thế, đứng lên
        ('kn3_truc_lam', 'a'): ('ngamB', 'quatA', 12, [
            'In one round flowing motion he lowers the bow and tips it over from upright to lying flat at his waist, at the same time one leg sweeps out wide along the ground and his body sinks low, cape swinging around him; he puts three arrows on the string and draws them back together.',
            'The bow turns slowly like a wheel from vertical to horizontal while he steps out wide and sinks into a low stance, cape flowing in a big curve; at the end three arrows are drawn on the flat bow. Nothing is shot.',
            'Keeping his eyes on the target he sinks down into a wide low stance and tilts the bow flat; the string stays pulled; three arrows fan out on the string. Calm and smooth, cape swaying, nothing is shot.']),
        ('kn3_truc_lam', 'b'): ('quatA', 'ngamB', 16, [
            YEN + 'in the low stance he holds still; the string snaps straight and all three arrows are gone at once, the right hand opens wide behind him, the cape is blown back; he keeps the low stance a while with the flat empty bow; then at the end he rises, turns the bow upright and draws one new arrow.',
            YEN + 'the three arrows are gone at once, the string is straight, the right hand is flung open, cape and ponytail stream back; he stays low with the flat bow for a long while, cape waving softly; at the very end he stands up, the bow upright again with one new arrow drawn.',
            'He releases the three arrows at once: the string snaps straight, the arrows are gone, the right arm sweeps back elegantly. He remains in the low wide stance, the empty bow still lying flat in front of him, cape waving; then he rises smoothly to standing, lifts the bow upright and draws one arrow.']),
        # chiêu 4: a = nhún rồi bật lên không, chĩa tên chúc xuống; b = buông tên, lượn xuống, đáp đất, đứng lên (độ cao do mã cộng thêm)
        ('kn4_linh_loc', 'a'): ('ngamB', 'khongB', 12, [
            'He bends his knees deeply, then springs up: both feet leave the ground, knees tucked, cape and ponytail fly up; in the air he tilts the drawn bow down toward the ground in front of him. The arrow is never released.',
            'A light wuxia leap: he crouches low gathering strength, cape settling on the ground, then jumps, legs trailing, cape thrown up above his shoulders, and aims the drawn bow downward. Nothing is shot.',
            'He crouches, then rises into the air with one smooth weightless jump, cape opening like wings, then he leans forward and points the drawn bow down. Nothing is shot.']),
        ('kn4_linh_loc', 'b'): ('khongB', 'ngamB', 16, [
            'Floating in the air he releases: the string snaps straight, the arrow is gone, the right hand opens behind his ear; he hangs in the air for a moment with the cape spread wide, then sinks gently, lands softly in a deep crouch with knees bent, then stands up and draws a new arrow.',
            'In the air the arrow is gone at once and the string is straight, the right hand flung open; the cape spreads like a parachute while he drifts down; his toes touch the ground, he lands in a low crouch, cape falling around him; then he rises calmly, nocks an arrow and draws.',
            'He shoots down from the air, string straight, arrow gone, body pushed back lightly; both legs stretch down, he lands lightly on bent knees, stays low for a moment, then stands up and draws the bow again.']),
        # chiêu 5: a = hạ tên, nâng cung ngang qua đầu như dâng lễ; b = hạ cung, mở tấn rộng, giương hết cỡ; c = buông tên, dang tay đứng yên trong gió rất lâu
        ('kn5_van_tien', 'a'): ('ngamB', 'dangcA', 12, [
            'Slow solemn ritual: he relaxes the string and slides the arrow back into the quiver, brings the bow level in front of his chest, takes it with both hands, draws his feet together and lifts it high above his head, head bowing a little. Calm and graceful. Nothing is shot.',
            'He lowers the drawn bow, the arrow goes back into the quiver behind his shoulder, he turns the bow horizontal, and with both hands raises it smoothly above his head like an offering, cape settling. Nothing is shot.',
            'With calm ceremony he stops aiming, puts the arrow away, holds the bow flat in both hands and lifts it overhead, standing up straight with feet together. Nothing is shot.']),
        ('kn5_van_tien', 'b'): ('dangcA', 'cangC', 16, [
            'He holds the bow overhead a moment; then one foot slides far out into a wide deep stance while the bow comes down in a big slow arc, the right hand takes one arrow from the quiver, sets it on the string and pulls back slowly and steadily to a huge full draw; a strong wind lifts the cape. Nothing is shot.',
            'From the overhead pose he lowers the bow in front of him, steps out wide and sinks down, puts an arrow on the string and opens the bow slowly with his whole chest, cape rising behind him. Nothing is shot.',
            'He brings the bow down and at the same time sinks into a wide stance, the right hand draws an arrow and pulls the string far back, very slow and powerful; cape and hair start to blow. Nothing is shot.']),
        ('kn5_van_tien', 'c'): ('cangC', 'ngamB', 16, [
            YEN + 'in the wide stance the string snaps straight and the arrow is gone, the right hand opens and stretches far back behind him, cape and ponytail stream back in a strong wind; he holds this open pose a long time, cape waving; at the very end he stands up and draws one new arrow.',
            YEN + 'the arrow is gone at once, the string is straight, the right arm flies back with an open hand; he stays rooted in the wide stance a long while in the strong wind, cape and hair waving; at the end he rises calmly, takes a new arrow and draws.',
            YEN + 'he lets go: string straight, arrow gone, right hand open behind the ear, the cape is blown far back and keeps waving; he does not move for a long while; at the very end he stands up with a new arrow drawn.'])}
# lời riêng cho từng hướng (ghi đè)
RIENG = {('kn1_truy_hon', 'a', 'south'): [
            'Nothing is shot: the string stays pulled back and the wooden arrow stays on the bow in every frame. He only hops: knees bend, both feet leave the ground, cape and ponytail fly up, then he lands in a very low stance with legs spread wide left and right.',
            'One quiet hop with the bow held still at full draw, arrow never released: up in the air with tucked knees, cape billowing, then down into a deep wide squat with legs spread far apart.'],
         ('kn1_truy_hon', 'b', 'north'): [
            'Seen from behind. He releases: the arrow is gone, his right arm is flung open to the right side; the bow stays wide and horizontal in front of his chest, both bow tips always visible left and right of his body; cape blown toward us; he stays in the low wide stance a while, then stands up and raises the wide bow again with a new arrow pointing up.',
            'Seen from behind. Recoil after the shot: right hand opens beside his head, the wide horizontal bow sinks slowly to waist height, its two tips sticking out left and right of the body, cape and hair blown; he holds the low wide stance, then rises, lifts the bow back above his shoulders and draws again, arrow pointing up.']}
for _h in ('west', 'south', 'north'):
    RIENG[('kn2_lien_chau', 'a', _h)] = [
        YEN + 'the right hand opens, the string snaps straight and the arrow is gone, the cape and ponytail bounce; the right hand at once puts a new arrow on the string and pulls it back to the cheek.',
        YEN + 'quick shot: string snaps straight, arrow gone, right hand opens beside the ear, cape jumps; then a new arrow is already on the string and is pulled back.']
    RIENG[('kn2_lien_chau', 'c', _h)] = [
        YEN + 'first he holds the full draw on one leg; then the right hand opens and stretches back, the string snaps straight and the arrow is gone, cape and ponytail stream back; he balances on one leg a while; then the raised foot comes down and the right hand puts a new arrow on the string and pulls it back.',
        YEN + 'on one leg he waits; the string snaps straight, the arrow is gone, the right hand opens beside the ear, the cape waves softly in the wind for a while; at the very end the raised foot is set down and a new arrow is drawn back to the cheek.']
BO = {'kn1_truy_hon': {'west': [('a', 2, list(range(13))), ('b', 1, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 13, 14, 15, 16])],
                       'south': [('a', 4, list(range(13))), ('b', 1, [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 14, 15, 16])],
                       'north': [('a', 2, list(range(13))), ('b', 7, [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16])]},
      # 5 phát bắn nhanh, xoay một vòng, đứng một chân bắn mũi cuối; vòng xoay hướng lên mượn dáng nghiêng và chính diện của hướng ngang cho đúng mặt
      'kn2_lien_chau': {'west': [('a', 1, [0])] + [('a', 1, [1, 2, 4, 5, 7, 8])] * 5 + [('b', 1, [1, 2, 3, 4, 5, 6, 7, 8, 10, 12]), ('c', 5, [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16])],
                        'south': [('a', 1, [0])] + [('a', 1, [3, 4, 5, 6, 7, 8])] * 5 + [('b', 2, [3, 4, 5, 6, 7, 8, 12]), ('c', 5, [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16])],
                        'north': [('a', 4, [0])] + [('a', 4, [2, 3, 4, 6, 7, 8])] * 5 + [('b', 1, [1]), ('b', 1, [3, 4, 5], 'west'), ('b', 1, [5, 6, 7, 8, 12]), ('c', 5, [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16])]},
      'kn3_truc_lam': {'west': [('a', 3, [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 12]), ('b', 1, [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 13, 15]), ('b', 3, [12, 16])],
                       'south': [('a', 1, [0, 1, 2, 3, 5, 6, 7, 8, 12]), ('b', 1, [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14])],
                       'north': [('a', 3, [0, 1, 2, 3, 4, 5, 6, 7, 8, 11, 12]), ('b', 1, [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16])]},
      'kn4_linh_loc': {'west': [('a', 2, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 12]), ('b', 2, [2, 3, 4, 5, 6, 7, 8, 9, 10, 16])],
                       'south': [('a', 1, [0, 1, 2, 4, 5, 6, 7, 8, 12]), ('b', 1, [2, 3, 4, 5, 6, 7, 8, 9, 10, 16])],
                       'north': [('a', 1, [0, 1, 2, 3, 5, 6, 7, 8, 12]), ('b', 3, [3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 16])]},
      'kn5_van_tien': {'west': [('a', 2, [0, 2, 3, 4, 5, 6, 7, 8, 12]), ('b', 2, list(range(1, 15))), ('c', 3, list(range(3, 17)))],
                       'south': [('a', 1, [0, 3, 4, 5, 6, 7, 8, 9, 12]), ('b', 1, [1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13]), ('c', 2, list(range(2, 17)))],
                       'north': [('a', 2, [0, 1, 2, 3, 5, 6, 7, 8, 9, 12]), ('b', 2, list(range(2, 15))), ('c', 3, list(range(3, 17)))]}}
def o_lon(dang, h):
    p = f'{G}khoa/c_{dang}_{h}.png'; os.makedirs(os.path.dirname(p), exist_ok=True)
    a = Image.open(f'{G}dang/{dang}/{h}.png').convert('RGBA'); t = Image.new('RGBA', (O, O)); t.paste(a, (DX, DY), a); t.save(p); return p


def mot(don, doan, h, ban):
    dau, cuoi, n, mo = DOAN[(don, doan)]; mo = RIENG.get((don, doan, h), mo) if ban > 3 else mo; ra = f'{G}{don}/doan/{doan}/{h}_{ban}'
    if os.path.exists(f'{ra}/{n:02d}.png'): return
    q = dict(description=f'{mo[ban % len(mo)]} {cn.MAT[h]} {SACH}'[:1000], frame_count=n, first_frame_url=ai.tai_len(o_lon(dau, h)), last_frame_url=ai.tai_len(o_lon(cuoi, h)),
             direction=h, view='low top-down', subject_description=cn.NGUOI['moc_cung'], initial_pose='aiming at full draw', seed=200 + 7 * ban)
    for _ in range(40):
        t = ai.mcp('animate_image_pixminimax', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
        if m: break
        if 'validation' in t: raise SystemExit(t[:500])
        time.sleep(20)
    os.makedirs(ra, exist_ok=True); ai.cho_xong(m.group(1), ra + '/{:02d}.png', n + 1); print(ra, flush=True)


def bang(don, doan, ra, K=2):
    d = f'{G}{don}/doan/{doan}'; ds = sorted(os.listdir(d)); n = DOAN[(don, doan)][2] + 1; W = Image.new('RGB', (n * 140 * K, len(ds) * 130 * K), (95, 110, 120))
    for j, x in enumerate(ds):
        for i in range(n):
            a = Image.open(f'{d}/{x}/{i:02d}.png').convert('RGBA').crop((18, 24, 158, 154)); a = a.resize((a.width * K, a.height * K), 0); W.paste(a, (i * 140 * K, j * 130 * K), a)
    W.save(ra); print(ra, ds)


def lam(don):
    """BO[don][h] = [(đoạn, bản, [khung])] -> lan30, chỉ giữ khối người + cung."""
    for h, ds in BO[don].items():
        d = f'{G}{don}/lan30/{"east" if h == "west" else h}'; os.makedirs(d, exist_ok=True); [os.remove(f'{d}/{f}') for f in os.listdir(d)]; i = 0
        for doan, ban, ks, *g in ds:
            for k in ks:
                a = cn.khoi_lon(Image.open(f'{G}{don}/doan/{doan}/{(g or [h])[0]}_{ban}/{k:02d}.png').convert('RGBA')); (ImageOps.mirror(a) if h == 'west' else a).save(f'{d}/{i:02d}.png'); i += 1
        print(don, h, i)


if __name__ == '__main__':
    if sys.argv[1] != 'gen': lam(sys.argv[1]); sys.exit()
    don, ds = sys.argv[2], sys.argv[3].split(','); hs = sys.argv[4].split(',') if len(sys.argv) > 4 else ['west', 'south', 'north']; bs = [int(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 else [1, 2, 3]
    with ThreadPoolExecutor(9) as ex: list(ex.map(lambda a: mot(don, *a), [(d, h, b) for d in ds for h in hs for b in bs]))
