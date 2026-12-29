# phác chiêu 3 rìu nữ lần 6 (theo rìu của game khác): A Cự Phủ, B Kéo Rìu Phá Trận, C Xử Trảm. PIXELLAB_KHOA=2 python .../gen.py hinh | bai <ten,..> | dong
import os, sys; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2']
import cuoi_ngua_ai as ai, chieu_riu_nu_bai as b
from PIL import Image
from giap import job
from chieu_riu_nu import G
from concurrent.futures import ThreadPoolExecutor
R = 'gen_ai/ket_qua/tho/rnu4/'
C = ' High quality detailed pixel art, crisp pixels, rich shading, no character, no hands, no ground, no smoke, no dust, no text, transparent background.'
H = {'riu': ((248, 248), 'A colossal legendary battle axe standing exactly upright, seen from the side: straight dark red-brown wooden shaft with gold rings going down to the bottom center, at the top a massive ornate gold and red-bronze axe head with one enormous wide curved steel blade on the RIGHT side with a bright razor edge, three short steel spikes on the left and top, glowing amber inlay lines. Monumental, heavy, sacred weapon.' + C),
     'song': ((232, 240), 'A towering crescent wave of molten bronze and white-hot gold ripped up from below by a giant axe cut, sweeping from the lower left up to a sharp pointed crest at the upper right, thick at the bottom, thin tapered tip, dark red outer rim, bright ivory-white cutting edge on the outside, droplets of molten gold flying off. Violent, sharp, blade-like, not water.' + C),
     'toe': ((160, 96), 'A fierce spray of white-hot and orange metal sparks thrown up and to the left by a heavy steel blade dragged along the ground at the right end, long thin streaks, low and wide, dense at the lower right corner.' + C),
     'ham': ((144, 248), 'One single colossal spectral executioner axe blade standing vertically, a giant crescent blade whose razor-sharp bright white edge faces RIGHT, body of translucent dark crimson red and black metal with thin gold engraved lines, menacing, sharp points at top and bottom, faint crimson glow.' + C),
     'vet': ((96, 96), 'One single deep glowing axe wound mark: a short thick diagonal slash of burning crimson light with a white-hot core and golden sparks at both tapered ends, from upper left to lower right.' + C)}


def nen(n=256):      # khung 256: chân giữa x=104, đất y=208
    f = f'{G}tay/cam_east_256.png'; a = Image.open(b.dau('east')).convert('RGBA'); w = Image.new('RGBA', (n, n)); w.paste(a, (104 - 88, 208 - 160)); w.save(f); return f


NG = 'a small chibi woman warrior with a long red braid holding a big heavy battle axe with a wide steel blade, gold ornament and long wooden shaft in both hands'
NGC = 'a small chibi woman warrior with a long red braid holding a GIGANTIC battle axe, its head bigger than her whole body, in both hands'
_S = ' Both hands stay on the shaft. The axe is rigid, always the same size and shape. She never twirls the axe. Weighty, brutal, snappy strikes, no dust, empty background.'
BAI = {'d_keo': ('', NG, 'Raw power charge: she drops the axe head to the ground BEHIND her and sprints forward to the right, body leaning far forward, both hands dragging the shaft, the heavy axe head trailing and grinding on the ground behind her, braid streaming; she runs like this for many steps, faster and faster; then plants her front foot, twists her hips and RIPS the axe up from the ground behind her in one enormous rising cut from low to high in front of her, body stretched up, axe ending high above her head; holds; returns to her guard.' + _S),
       'd_xu': ('', NG, 'Brutal execution: a short heavy diagonal chop down ahead, then a hard backhand cut from low right to high left, then a heavy horizontal cut across; then she slowly draws the axe far back behind her shoulder at waist height, twisting her whole body, glaring, holds a long breath; then one merciless WIDE HORIZONTAL cleave from behind her all the way to the front at chest height with her whole body in a long deep lunge; freezes in the finish; returns to her guard.' + _S),
       'd_day': ('', NG, 'Unstoppable shove charge: she turns the axe so the long shaft lies across in front of her chest, axe head forward, and rams forward to the right like a bull, shoulder low, both arms braced against the shaft, legs pumping in a powerful low running cycle, braid flying straight back; she keeps running and pushing like this for the whole animation, faster and faster, sometimes giving an extra hard shoulder shove; at the very end returns to her guard.' + _S),
       'd_bay': ('', NG, 'Aerial duel, she is floating high in the air the whole time, feet never touching ground, knees bent, clothes and braid blowing: a rising uppercut cut with the axe, body twisting up after it; then she blocks an attack with the shaft held high; then a backhand cut from low left to high right; pulls the axe in, blocks low; then another rising cut stretching her whole body upward; quick, fluid, acrobatic, always airborne; ends in the starting pose.' + _S),
       'd_truot': ('', NG, 'Surfing slide: she slides fast downhill to the right in a low sideways surfing stance, knees deeply bent, feet planted apart and never stepping, braid and ribbons streaming back; the axe head drags low behind her; she rakes it low from behind to front in a scooping flick that flings things forward, brings it back low behind her, ducks low under an attack, scoops again harder, ducks, then a big scooping flick upward; always sliding; ends in the starting pose.' + _S),
       'd_buoc': ('', NG, 'Calm deadly walk: she lowers the axe to one side so the head hangs low behind her near the ground, and walks slowly forward to the right with quiet steady steps, upright, chin low, eyes fixed ahead, braid swaying gently; many slow steps of an even walk cycle; the axe stays low behind her and never swings; at the end she stops and returns to her guard.' + _S),
       'd_mot': ('', NG, 'One single perfect cut, like a sword draw: she sinks very low with the axe hidden low behind her hip, completely still for a long moment; then in one instant she glides forward in a long low lunge and the axe has already passed: one clean rising cut, ending with her body stretched low and long, axe extended far out in front and up; she stays frozen in that finish, perfectly still, for a very long time, only the braid settles; then slowly straightens and returns to her guard. Only ONE cut in the whole animation.' + _S),
       'd_moc': ('', NG, 'Hook and throw, no cutting: she reaches the axe far out low in front of her and hooks something heavy with the inner corner of the axe blade, pulls it in with her whole body leaning back; then drops her hips under the weight and heaves the hooked weight up in a big slow arc over her head, body bent backward like a wrestler, axe head pointing up high, releasing it to the sky; she holds the axe high looking up; then grips it and YANKS the axe straight down to her waist as if pulling down a rope, knees bending deep; holds; returns to her guard.' + _S),
       'd_an': ('', NG, 'Seal stamp, no cutting: she swings the axe upright so the shaft is vertical in front of her with the axe head at the TOP above her head and the butt end of the shaft down; lifts the whole vertical axe up high with both hands, then SLAMS the butt end of the shaft straight down on the ground; stands proud, feet apart, both hands on the upright axe planted like a banner, holding still for a long time, braid and ribbons blowing; then returns to her guard.' + _S),
       'd_cu': ('cu', NGC, 'The gigantic axe is extremely heavy: she drags it back, heaves it up over her shoulder with her whole body, and brings it crashing down ahead; the weight pulls her forward a step; she grits her teeth, uses the momentum to haul it back up from the ground and around behind her at waist height, braces both legs, then one colossal WIDE HORIZONTAL cleave from behind her all the way across to the front, braid flying; the weight drags her a half step; she plants the axe and stands proud; returns to her guard.' + _S)}
A = {'song': ('song', 'The crescent wave of molten bronze rips upward: it starts as a short low cut at the lower left, surges up to its full towering height, then the metal tears into slender droplets of gold that fly off and vanish. Empty at the end.', 'a towering blade-like crescent wave of molten bronze', 0),
     'toe': ('toe', 'Continuous fierce spray of metal sparks streaming to the upper left from the lower right corner, seamless loop, same place.', 'a spray of hot metal sparks', 1)}


def bai(t, s):
    d, su, m = BAI[t]; u = ai.tai_len(nen() if not d else R + sys.argv[3]); o = f'{G}kn3/{t}/east_{s}'; os.makedirs(o, exist_ok=True)
    job('animate_image_pixminimax', dict(description=m[:1000], frame_count=40, first_frame_url=u, last_frame_url=u, direction='east', view='low top-down', subject_description=su, seed=s), o + '/{:02d}.png', 41)


if __name__ == '__main__':
    k = sys.argv[1]
    if k == 'hinh':
        u = ai.tai_len(nen()); V = [('create_image_pixen', dict(description=H[n][1][:1000], width=H[n][0][0], height=H[n][0][1], no_background=True, seed=s), f'{R}{n}{s}_' + '{}.png') for n in H for s in (1, 2, 3)]
        V += [('edit_image_pro_flash', dict(image_url=u, description='Make ONLY her battle axe gigantic: the same axe design (gold ornament, steel blade, wooden shaft) but the axe head is now bigger than her whole body, with a longer thicker shaft, glowing faintly amber along the gold inlay. She still holds the shaft with both hands in the same pose. Exactly the same woman: same face, long red braid, yellow ribbons, clothes, same body size and same position. Keep the pixel art style and black outline, whole axe inside the picture.', no_background=True, seed=s), f'{R}cu{s}_' + '{}.png') for s in (1, 2, 3)]
        with ThreadPoolExecutor(12) as ex: list(ex.map(lambda v: job(*v), V))
    elif k == 'bai':
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda v: bai(*v), [(t, s) for t in sys.argv[2].split(',') for s in (1, 2)]))
    else:
        def m(v): n, f = v; ten, d, su, lap = A[n]; u = ai.tai_len(R + f); os.makedirs(R + 'd_' + n, exist_ok=True); q = dict(description=d + ' Empty background.', frame_count=8, first_frame_url=u, direction='east', view='low top-down', subject_description=su, seed=1); q.update(dict(last_frame_url=u) if lap else {}); job('animate_image_pixminimax', q, R + 'd_' + n + '/{:02d}.png', 9)
        with ThreadPoolExecutor(4) as ex: list(ex.map(m, [x.split('=') for x in sys.argv[2:]]))
