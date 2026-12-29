"""Kiếm nam, làm lại 5 chiêu theo KỸ THUẬT ĐẠI KIẾM (user 24/12: "đại kiếm thì phải có những kĩ năng sử dụng kiếm chứ đây thiên kiếm chưởng hơn"). Anh cầm kiếm thật đánh, hiệu ứng chỉ bám lưỡi kiếm.
   PIXELLAB_KHOA=2 python tools/chieu_kiem_nam_moi.py tên[,tên] seed,seed  -> gen_ai/don_moi/kim_kiem_nam/moi/<tên>/east_<seed>/00..40.png (256x224, giữa chân x=110, đất y=196)
   python tools/chieu_kiem_nam_moi.py bang tên seed,seed -> bảng soi khung"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai
from PIL import Image, ImageDraw
sys.path.insert(0, 'gen_ai/ket_qua/tho/rnu2'); from giap import job
from concurrent.futures import ThreadPoolExecutor
G = 'gen_ai/don_moi/kim_kiem_nam/moi/'; CAM = 'gen_ai/ket_qua/kim/lam_lai/kiem_nam/cam_du_mui.png'; W, H = 256, 224
NGUOI = 'a chibi young swordsman with long silver-lavender hair in a high ponytail, small gold crown, white and gold armour, gold round shoulder guards, dark cape with gold trim, holding one huge broad steel greatsword with gold edges and a gold crossguard'
_S = ' The greatsword is heavy and rigid, always the same size and shape, always gripped in his hands. Real swordsmanship: hips, shoulders and feet drive the blade. He never twirls. Clean sharp poses, snappy strikes. No light, no trail, no dust, empty background.'
BAI = {
 'c1': 'He sinks into a very low wide stance, draws the greatsword far back behind his hip with the blade pointing backwards, and stays perfectly still for a long breath, only hair moving. Then in one instant he takes a huge step forward, his whole body unwinding into ONE single flat horizontal cut across the front, and freezes at the end in a long low lunge, blade fully extended. He holds, then slowly stands up into his guard.',
 'c2': 'Half-sword fencing: his left hand grips the middle of the blade so the greatsword becomes a short spear. With quick light steps he makes a short low thrust, a short high thrust, ducks under and thrusts upward, strikes forward with the pommel, then lets the left hand slide back to the hilt and makes one very long deep lunging thrust straight forward with the full length of the sword. He returns to his guard.',
 'c3': 'He lets the greatsword tip fall to the ground behind him and drags it with heavy running steps, then kicks the back of the blade with his foot so it flies up in one tall rising cut from the ground to high above him; the weight of the sword pulls him up on his toes, he lets the blade drop onto his shoulder, and heaves it off the shoulder in a wide diagonal cut to low front. He returns to his guard.',
 'c4': 'He stabs the greatsword point down into the ground in front of him, holds the hilt with both hands and vaults: his whole body swings sideways through the air around the standing sword with a flying double kick forward; he lands crouching in front of it, pulls the sword out of the ground behind him over his shoulder, and cuts low forward. He returns to his guard.',
 'c4b': 'He drops the greatsword flat, jumps onto the flat of the blade with both feet and slides forward on it like a board, low, knees bent, cape and hair flying back; then he stamps on the hilt so the sword flips up into his hands, and he uses the same motion for one rising cut in front of him. He lands and returns to his guard.',
 'c5': 'A grandmaster shows the greatsword form of five masters, every stance different and flowing: raises the flat of the blade as a shield and shoves forward with his shoulder; a low sweeping cut at the shins; a rising cut; the sword held high beside his head like a bull horn, then a thrust; steps back, lifts the greatsword straight above his head with both hands, holds a long breath, and brings down one enormous final cut into a deep lunge.'}

# bài múa liên hoàn, kết ở thế thủ thấp của c1/3 khung 12 để nối vào nhát Nhất Thiểm (user 24/12: "những đường múa kiếm uy lực mãn nhãn")
KET = {'m1': 'c1/east_3/12.png', 'm2': 'c1/east_3/12.png', 'm3': 'c1/east_3/12.png'}
BAI |= {
 'm1': 'A grandmaster performs a fast, ferocious greatsword dance, never pausing, every cut different and flowing out of the last: a wide rising diagonal cut from low behind to high front; the blade turns over above his head and crashes down in a heavy diagonal cut; a flat backhand cut at waist height with a long side step; he drops very low and sweeps the blade along the ground; springs up with a tall vertical rising cut, both feet leaving the ground; lands and coils into a very low stance with the sword drawn far back behind him.',
 'm2': 'A grandmaster attacks with a relentless chain of powerful greatsword cuts, stepping forward with each one: heavy diagonal cut down, instantly reversed into a diagonal cut up, making a great X; he lets the momentum carry the sword behind his back and over the other shoulder into a crushing horizontal cut; a short retreat pulling the blade in, then a violent lunging thrust; rips the sword up out of the thrust; then coils into a very low stance with the sword drawn far back behind him.',
 'm3': 'A grandmaster performs an elegant and violent greatsword form with big flowing footwork, cape and long hair whipping: he glides forward and cuts low to high; leaps, and in the air cuts from high to low, landing in a deep crouch with the blade on the ground; cuts backwards and up over his shoulder; turns his hips and cuts flat from left to right, then right to left; slides back into a very low stance with the sword drawn far back behind him.'}

# bản 3, chiêu 2 (múa đâm) và chiêu 4 (múa trên không); DAU: khung đầu riêng
KET |= {'p2': 'c2/east_2/19.png', 'p4': 'c4/east_2/03.png'}; DAU = {'p4': 'c4b/east_2/22.png'}
BAI |= {
 'p2': 'A grandmaster performs an elegant, very fast thrusting dance with the greatsword, light gliding footwork, every thrust in a different direction and flowing out of a curved cut: a long straight thrust forward; the blade sweeps back over his head in a wide arc into a high thrust to the upper front; he sinks and thrusts low to the front; a backhand rising flick; he hops forward and thrusts steeply down; a flat circular cut, then a deep lunging thrust; he draws the blade upright beside his shoulder.',
 'p4': 'A grandmaster fights in mid air, both feet off the ground, cape and long hair streaming: from the raised sword he cuts steeply down to the front, kicks off the air, lifts his knees and cuts flat from right to left, turns his hips and cuts back up from low to high, hangs in the air with the sword raised far behind his head, then drops with a crushing vertical cut into a deep crouch on the ground; he rises and lifts the sword upright.'}


def dau(): f = G + 'cam_256.png'; os.makedirs(G, exist_ok=True); b = Image.new('RGBA', (W, H)); b.paste(Image.open(CAM), (55, 62)); b.save(f); return f


def mua(viec, n=40):
    u = ai.tai_len(dau())
    cuoi = {f: ai.tai_len(G + f) for f in {KET[t] for t, _ in viec if t in KET}}
    dau_ = {t: ai.tai_len(G + f) for t, f in DAU.items() if t in {v[0] for v in viec}}
    def mot(v): t, s = v; d = f'{G}{t}/east_{s}'; os.makedirs(d, exist_ok=True); job('animate_image_pixminimax', dict(description=(BAI[t] + _S)[:1000], frame_count=n, first_frame_url=dau_.get(t, u), last_frame_url=cuoi.get(KET.get(t), u), direction='east', view='low top-down', subject_description=NGUOI, seed=s), d + '/{:02d}.png', n + 1)
    with ThreadPoolExecutor(18) as ex: list(ex.map(mot, viec))


def bang(t, seeds, ra, k=range(0, 41, 2)):
    k = list(k); V = Image.new('RGB', (7 * 256, -(-len(k) // 7) * 200 * len(seeds)), (64, 78, 60)); d = ImageDraw.Draw(V)
    for j, s in enumerate(seeds):
        for i, q in enumerate(k):
            f = f'{G}{t}/east_{s}/{q:02d}.png'; x, y = i % 7 * 256, (i // 7 + j * -(-len(k) // 7)) * 200
            if os.path.exists(f): a = Image.open(f).convert('RGBA').crop((0, 24, 256, 224)); V.paste(a, (x, y), a)
            d.text((x + 4, y + 2), f'{t} s{s} {q}', fill='yellow')
    V.save(ra)


if __name__ == '__main__':
    if sys.argv[1] == 'bang': bang(sys.argv[2], [int(x) for x in sys.argv[3].split(',')], sys.argv[4], range(*[int(x) for x in sys.argv[5].split(':')]) if len(sys.argv) > 5 else range(0, 41, 2))
    else: mua([(t, int(s)) for t in sys.argv[1].split(',') for s in sys.argv[2].split(',')])
