"""Gen lại đòn J, JJ, JJJ, K trên dáng gốc CẦM vũ khí thật trong tay (state 'Cam ...', gen_ai/don_moi/<nv>/cam_id.txt).
   python tools/don_gen.py gen <nv> <don> [hướng,..]  (v3, 4 lượt/hướng)     python tools/don_gen.py tai <nv> <don>"""
import json, shutil, os, re, subprocess, sys, time
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai

G = 'gen_ai/don_moi/'
HUONG = ['east', 'south', 'north']
NHIN = {'east': 'Seen from the side, facing right: the attack goes to the right.',
        'south': 'Seen from the front, facing the viewer: the attack comes toward the viewer, down the screen.',
        'north': 'Seen from behind, facing away: the attack goes away from the viewer, up the screen.'}
CHUNG = ('The {vk} is one rigid object with the same shape and size in every frame: it never bends, shrinks or blurs, '
         'and stays gripped in the hands. It may pass in front of the head. No trail, no glow, no sparks, no splash, no dust.')
VK = {'kim_kiem_nam': 'big straight double-edged broad greatsword with a gold crossguard and gold-trimmed blade'}
DON = {'kim_kiem_nam': {
  'j1': (12, 'From the ready stance, one fast diagonal slash: the greatsword swings from high above the rear shoulder down across '
             'the body to low in front, the body twisting with it, then returns to the ready stance'),
  'j2': (12, 'Rising slash: first the greatsword is lowered so its tip nearly touches the ground in front of the feet, the body '
             'crouching low; then in one fast powerful upward cut the blade sweeps from the ground up through the target in front to '
             'high above the head, the body straightening with it; then the sword comes back down to the ready stance'),
  'j3': (16, 'Finishing spin attack: the character spins a full turn in place swinging the greatsword in a wide horizontal circle '
             'around the body, then ends with one heavy downward chop in front, then returns to the ready stance'),
  'trung': (8, 'Gets hit hard by a blow from the front: the body jerks backward, head snaps back, staggers one step back still '
                'holding the greatsword, then recovers to the ready stance'),
  'nga': (8, 'Knocked down by a heavy blow from the front: flies backward and falls flat on the back on the ground, the greatsword '
             'dropping beside the body, lies still'),
  'k': (16, 'Raises the greatsword high above the head with both hands, leaps up into the air, then slams down driving the '
            'greatsword in a huge vertical chop into the ground in front, holds the impact pose, then rises back to the ready stance'),
}}

VK['kim_kiem'] = 'slender straight silver double-edged sword with a small crossguard and a white tassel at the pommel'
DON['kim_kiem'] = {k: (n, t.replace('greatsword', 'sword').replace('with both hands', 'in the right hand'))
                   for k, (n, t) in DON['kim_kiem_nam'].items()}

VK['kim_giao'] = 'long spear with a broad leaf-shaped steel spearhead, a red tassel below the head and a long brown wooden shaft'
DON['kim_giao'] = {
  'j1': (12, 'From the ready stance, one fast straight thrust: pulls the spear back, then lunges forward stabbing the spearhead '
             'straight ahead at full arm length, then pulls back to the ready stance'),
  'j2': (12, 'Wide horizontal sweep: swings the whole spear in a wide flat arc from one side across the front to the other side at '
             'waist height, the body turning with it, then returns to the ready stance'),
  'j3': (16, 'Leaps up holding the spear high overhead with both hands, then comes down slamming the spearhead down onto the ground '
             'in front, holds the impact pose, then rises back to the ready stance'),
  'k': (16, 'Hundred-point spear: a rapid flurry of many quick straight thrusts forward, the spearhead stabbing out and back again '
            'and again at slightly different heights, then one last powerful deep lunge thrust, then returns to the ready stance'),
  'trung': (8, DON['kim_kiem_nam']['trung'][1].replace('greatsword', 'spear')),
  'nga': (8, DON['kim_kiem_nam']['nga'][1].replace('greatsword', 'spear')),
}


VK['moc_gay'] = 'long green bamboo staff with jade rings'
DON['moc_gay'] = {
  'j1': (12, 'From the ready stance, one fast straight thrust: holding the staff with both hands, pulls it back, then lunges forward '
             'driving the front end of the staff straight ahead at full arm length, then pulls back to the ready stance'),
  'j2': (12, 'Low sweeping strike: crouches and swings the whole staff in a wide flat arc low at leg height from one side across the '
             'front to the other, the body turning with it, then rises back to the ready stance'),
  'j3': (16, 'Twirls the staff quickly overhead in a full circle with both hands, leaps up, then comes down slamming one end of the '
             'staff down hard onto the ground in front, holds the impact pose, then rises back to the ready stance'),
  'k': (16, 'Spins the staff once in front of the body, then raises it and plants one end firmly upright into the ground in front with '
            'both hands on top, head bowed as if channeling power into the earth, holds still, then pulls the staff out and returns '
            'to the ready stance'),
  'trung': (8, DON['kim_kiem_nam']['trung'][1].replace('greatsword', 'staff')),
  'nga': (8, DON['kim_kiem_nam']['nga'][1].replace('greatsword', 'staff')),
}

VK['moc_gay_nam'] = 'gnarled wooden staff wrapped in green vines with a spiral curled top'
DON['moc_gay_nam'] = {k: (n, m.replace(' she ', ' he ').replace(' her ', ' his ')) for k, (n, m) in DON['moc_gay'].items()}

VK['hoa_dai_dao_nu'] = 'guandao: a long dark pole with a big serrated red blade and red tassels'
DON['hoa_dai_dao_nu'] = {
  'j1': (12, 'From the ready stance, one fast diagonal chop: swings the guandao from high above the shoulder down across the body '
             'so the blade cuts to low in front, the body twisting with it, then returns to the ready stance'),
  'j2': (12, 'Wide horizontal sweep: swings the guandao in a big flat arc at waist height from one side across the front to the '
             'other, the long pole turning around the body, then returns to the ready stance'),
  'j3': (16, 'Leaps up raising the guandao high overhead with both hands, then comes down with a huge vertical chop driving the '
             'blade into the ground in front, holds the impact pose, then rises back to the ready stance'),
  'k': (16, 'Whirlwind: spins the guandao around the body in two fast full circles low at waist height, then finishes with one '
            'powerful rising slash from the ground up to high above the head, the blade pointing at the sky, holds, then returns '
            'to the ready stance'),
  'trung': (8, DON['kim_kiem_nam']['trung'][1].replace('greatsword', 'guandao')),
  'nga': (8, DON['kim_kiem_nam']['nga'][1].replace('greatsword', 'guandao')),
}

VK['tho_riu'] = 'great double-bladed battle axe: two big grey steel blades on a long wooden haft with gold bands'
DON['tho_riu'] = {
  'j1': (12, 'From the ready stance, one heavy diagonal chop: swings the great axe from high above the shoulder down across the '
             'body so the axe head cuts to low in front, the body twisting with the weight, then returns to the ready stance'),
  'j2': (12, 'Heavy horizontal swing: swings the great axe in a wide flat arc at waist height from one side across the front to '
             'the other, the weight pulling the body around, then returns to the ready stance'),
  'j3': (16, 'Raises the great axe high overhead with both hands, steps forward and brings it down in a huge vertical chop that '
             'buries the axe head into the ground in front, holds the impact pose crouched, then pulls it out and returns to the ready stance'),
  'k': (16, 'Spins once around with the great axe held out low, then lifts it high overhead and slams it straight down into the '
            'ground with all his strength, kneeling low on the impact, holds, then stands back up to the ready stance'),
  'trung': (8, DON['kim_kiem_nam']['trung'][1].replace('greatsword', 'great axe')),
  'nga': (8, DON['kim_kiem_nam']['nga'][1].replace('greatsword', 'great axe')),
}

VK['thuy_quat_nam'] = 'iron war fan: dark iron ribs with a pale blue wave-pattern leaf, held open in the right hand'
DON['thuy_quat_nam'] = {
  'j1': (12, 'From the ready stance, one quick forward slash with the open iron war fan: sweeps the fan edge diagonally from high '
             'to low in front of him like a blade, stepping in, then returns to the ready stance'),
  'j2': (12, 'Backhand slash: turns the wrist and sweeps the open fan horizontally back across the front at chest height, the '
             'long hair and sleeves swinging, then returns to the ready stance'),
  'j3': (16, 'Snaps the fan closed and thrusts it forward like a short rod, then spins once on the spot and snaps the fan open '
             'again with a wide powerful downward sweep in front, holds, then returns to the ready stance'),
  'k': (16, 'Raises the open fan high overhead with the right hand, then swings it down and across in one huge wide fanning '
            'motion as if blowing a strong gust forward, the robe and hair blown back, holds the finishing pose with the fan '
            'stretched forward, then returns to the ready stance'),
  'trung': (8, DON['kim_kiem_nam']['trung'][1].replace('greatsword', 'fan')),
  'nga': (8, DON['kim_kiem_nam']['nga'][1].replace('greatsword', 'fan')),
}

SUA = {   # lời dặn thêm cho riêng một hướng
  ('kim_kiem_nam', 'j3', 'east'): 'While spinning, the greatsword stays clearly visible the whole time, sweeping around the body at '
                                  'waist height; when the back is turned the blade still sticks out on both sides of the body.',
  ('kim_kiem_nam', 'k', 'south'): 'The blade stays plain polished steel with gold edges in every frame, never white, never glowing, '
                                  'never turning into light. When it hits the ground there is NO splash, NO shockwave, NO dust: '
                                  'only the sword stuck in the ground in front of the feet.',
  ('kim_kiem_nam', 'k', 'north'): 'Seen from behind: the chop goes AWAY from the viewer, so at the end the sword is driven into the '
                                  'ground in front of the character, up the screen, mostly hidden behind the body, never below the '
                                  'feet. The blade stays plain steel, no white light, NO splash, NO shockwave, NO dust.',
}
for k in ('j3', 'k'):
    for h in ('east', 'south', 'north'):
        if ('kim_kiem_nam', k, h) in SUA: SUA[('kim_kiem', k, h)] = SUA[('kim_kiem_nam', k, h)].replace('greatsword', 'sword')

SUA[('kim_kiem', 'j3', 'east')] = ('Seen from the side the whole spin is visible: she turns her back to the viewer, then faces left, '
                                  'then faces right again, the sword sweeping around her at waist height the whole time.')
SUA[('kim_kiem', 'k', 'south')] = ('The tassel stays short and hangs from the pommel. The blade stays plain silver steel, never white light. '
                                  'NO slash arc, NO splash, NO streaks at the feet: at the end only the sword tip touches the ground in front.')

SUA[('kim_giao', 'j1', 'east')] = ('A big lunge: the front foot steps far forward, knee bent, body leaning in, both arms fully '
                                  'extended so the spear shoots far out to the right, the spearhead travelling a long way.')
SUA[('kim_giao', 'j2', 'east')] = ('The spear visibly rotates: first the spearhead points backward behind the body, then it swings '
                                  'around in a big circle past the front of the body until it points forward again; the shaft is '
                                  'seen at clearly changing angles in every frame.')
SUA[('kim_giao', 'j2', 'north')] = ('The spear visibly rotates: the spearhead starts on the right side of the body, swings around '
                                   'in front of the character in a big flat circle, and ends on the left side; the shaft changes '
                                   'angle in every frame.')
SUA[('kim_giao', 'k', 'east')] = ('Every thrust is a long full-arm stab far out to the right and back, the spear sliding through '
                                 'the hands, the body leaning in; the last thrust is a huge lunge with a long step forward.')
SUA[('kim_giao', 'k', 'south')] = ('The thrusts go toward the viewer: the spearhead stabs down the screen, diagonally down-left '
                                  'and down-right in front of the feet, never sideways to the left.')

VK['kim_giao_nu'] = 'long slender all-silver spear with a narrow steel spearhead and a white tassel below the head'
DON['kim_giao_nu'] = dict(DON['kim_giao'])
for (n_, d_, h_), t_ in list(SUA.items()):
    if n_ == 'kim_giao': SUA[('kim_giao_nu', d_, h_)] = t_

SUA[('kim_giao_nu', 'j3', 'east')] = ('The spear stays a thin crisp silver line in every frame, never blurred, never white, never '
                                     'doubled; when it hits the ground there is no flash and no smear.')

CHUNG_RIENG = {'moc_cung': ('The wooden bow keeps exactly the same shape and size in every frame, only its string moves; it stays '
                            'in the left hand. A nocked arrow always lies on the bow with its tip pointing the way the shot goes. '
                            'Arrows are never drawn flying: an arrow vanishes the moment it is released. No trail, no glow, no '
                            'sparks, no leaves, no dust.')}
VK['moc_cung'] = 'wooden recurve bow'
DON['moc_cung'] = {
  'j1': (12, 'Starting at full draw aiming forward: releases the arrow, the string snaps forward and the bow arm recoils a little, '
             'the right hand quickly takes a new arrow from the quiver on the back, nocks it and draws the string back to the cheek '
             'again, ending in the same full-draw aiming pose'),
  'j2': (12, 'Rapid double shot: releases the arrow, quickly takes two new arrows from the quiver, nocks both together, draws back '
             'to the cheek and releases both at once, then nocks one more arrow and returns to the full-draw aiming pose'),
  'j3': (16, 'Kneeling power shot: drops down onto one knee keeping the bow up, takes a new arrow, draws the string slowly all '
             'the way back to the ear gathering power, holds, releases a powerful shot with a strong recoil, then stands back up '
             'into the full-draw aiming pose'),
  'k': (16, 'Arrow rain: tilts the whole drawn bow upward until the arrow points straight up at the sky above the head, releases, '
            'nocks and shoots straight up again quickly three times, then brings the bow back down to the full-draw aiming pose'),
  'trung': (8, 'Gets hit hard by a blow from the front: the body jerks backward, head snaps back, staggers one step back still '
               'holding the bow, then recovers to the aiming pose'),
  'nga': (8, 'Knocked down by a heavy blow from the front: flies backward and falls flat on the back on the ground, the bow '
             'dropping beside the body, lies still'),
}
for d_ in ('j1', 'j2', 'j3', 'trung'):
    SUA[('moc_cung', d_, 'south')] = ('Facing the viewer: the bow is held upright in front of the chest and the arrow points straight '
                                      'at the viewer, down the screen, never sideways.')
    SUA[('moc_cung', d_, 'north')] = ('Seen from behind: the arrow points away from the viewer, up the screen; the bow is in front of '
                                      'the character, partly hidden by the head and body.')
SUA.pop(('moc_cung', 'j3', 'north'), None)
# Mộc cung nữ: cung gỗ quấn dây leo có hoa; cùng cách làm với Mộc cung nam
CHUNG_RIENG['hoa_dai_dao_nu'] = CHUNG + (' The red blade is plain painted steel: never on fire, no flames, no embers, no smoke. '
                                         'Both hands stay on the pole.')
CHUNG_RIENG['tho_riu'] = CHUNG + (' The axe is plain steel and wood: no glow, no dust clouds, no flying rocks, no cracks, no '
                                  'impact stars, no motion trails. Both hands stay on the haft.')
CHUNG_RIENG['thuy_quat_nam'] = CHUNG + (' The fan is plain iron and paper: no water, no ice, no wind lines, no glow, no sparkles, '
                                        'no motion trails. Only one fan, always in the right hand.')
CHUNG_RIENG['hoa_dai_dao'] = CHUNG + (' The blade is plain steel: never on fire, no flames, no embers, no smoke, no glow, no '
                                      'motion trails. Both hands stay on the pole.')
CHUNG_RIENG['hoa_tieu4'] = CHUNG + (' The star is plain golden metal: no fire, no glow, no motion trails, no sparkles. Only one star.')
for _n in ('tho_dan_nu', 'tho_dan_nam'):
    CHUNG_RIENG[_n] = CHUNG + (' The zither stays a solid wooden zither in every frame, never glowing. No music notes, no sound '
                               'waves, no rings, no light, no dust. Only one zither.')
CHUNG_RIENG['moc_cung_nu'] = CHUNG_RIENG['moc_cung'] + ' The vine leaves and flowers on the bow stay fixed on the bow.'
VK['moc_cung_nu'] = 'vine-wrapped wooden bow'
DON['moc_cung_nu'] = {k: (n, m.replace(' he ', ' she ').replace(' his ', ' her ')) for k, (n, m) in DON['moc_cung'].items()}
DON['moc_cung_nu']['trung'] = (8, 'Gets hit hard by a heavy blow from the front: the whole body is knocked backward, the head snaps '
                                  'back, the bow arm flies out, she staggers two steps backward, then regains balance into the aiming pose')
DON['moc_cung_nu']['nga'] = (8, 'Knocked off her feet by a heavy blow from the front: flies backward away from the direction she faces, '
                                'lands flat on her back on the ground with the bow beside her, and lies still on her back')
for (n_, d_, h_), t_ in list(SUA.items()):
    if n_ == 'moc_cung': SUA[('moc_cung_nu', d_, h_)] = t_.replace(' he ', ' she ').replace(' his ', ' her ')


def cam(nv): return open(f'{G}{nv}/cam_id.txt').read().strip()

VK['tho_dan_nu'] = 'red wooden guzheng zither with golden flowers, held horizontally at the waist'
VK['tho_dan_nam'] = 'dark wooden guzheng zither with a bronze dragon carving, held horizontally at the waist'
DON['tho_dan_nam'] = {
  'j1': (12, 'Plays one sharp note: the right hand lifts above the strings and plucks them hard, the fingers flicking outward '
             'toward the front, the body leaning slightly forward, then the hand returns to the strings'),
  'j2': (12, 'Fast strum: the right hand sweeps across all the strings from one end of the zither to the other, then flicks '
             'back the other way, the sleeves fluttering, then returns to the ready stance'),
  'j3': (16, 'Lifts the zither high overhead with both hands, then brings it down and sets it flat on the ground in front while '
             'dropping onto one knee, then strikes the strings hard with both hands, holds, then stands back up holding the zither'),
  'k': (16, 'Kneels on one knee with the zither across the lap and plays fast with both hands, the fingers running over the '
            'strings, then raises the right hand high above the head with the fingers spread, holds, then points the hand '
            'forward, then stands back up to the ready stance'),
  'trung': (8, DON['kim_kiem_nam']['trung'][1].replace('greatsword', 'zither')),
  'nga': (8, DON['kim_kiem_nam']['nga'][1].replace('greatsword', 'zither')),
}
DON['tho_dan_nu'] = {k: (n, m.replace(' his ', ' her ')) for k, (n, m) in DON['tho_dan_nam'].items()}

VK['hoa_dai_dao'] = 'huge guandao: a long dark pole with a big curved dragon-engraved steel blade and a red tassel'
DON['hoa_dai_dao'] = {k: (n, m.replace(' her ', ' him ', 1) if k == 'j1' else m) for k, (n, m) in DON['hoa_dai_dao_nu'].items()}
for _h in ('east', 'south'):
    SUA[('hoa_dai_dao', 'j3', _h)] = ('The blade stays plain grey steel in every frame, fully visible, never covered by a light arc. '
                                     'Absolutely no swoosh arc, no yellow or orange trail lines.')

VK['hoa_tieu4'] = 'big four-bladed golden crescent throwing star'
DON['hoa_tieu4'] = {
  'j1': (12, 'Reaches over the right shoulder and pulls the big four-bladed throwing star off the back, swings it back at shoulder '
             'height, then throws it forward flat and spinning with a fast whip of the arm. After the release the hand is EMPTY '
             'and the star is gone (it flew away out of the picture); follow-through with the empty hand stretched forward'),
  'j2': (12, 'Pulls the big throwing star off the back, raises it high above the head with both hands, then hurls it forward hard '
             'from overhead. After the release both hands are EMPTY and the star is gone; she leans forward in the follow-through'),
  'j3': (16, 'Pulls the big throwing star off the back, spins once around on the spot holding it out, then hurls it down at the '
             'ground in front of her. After the release the hands are EMPTY and the star is gone; she ends crouched low with the '
             'empty throwing hand pointing at the ground'),
  'k': (16, 'Pulls the big throwing star off the back, holds it out to the side and spins the body once, then throws it forward '
            'with all her strength. After the release the hand is EMPTY and the star is gone: she keeps the empty right arm '
            'stretched forward for several frames waiting, then the star flies back into her hand, she catches it and puts it back '
            'on her back'),
  'trung': (8, DON['kim_kiem_nam']['trung'][1].replace('greatsword', 'throwing star on the back')),
  'nga': (8, DON['kim_kiem_nam']['nga'][1].replace('greatsword', 'throwing star on the back')),
}
# Cách mới (15/12): AI vẽ TAY KHÔNG (state "Tay khong"), phi tiêu cố định dán sau (tools/dan_tieu4.py) -> hình phi tiêu không đổi
_KH = ' Her hands are EMPTY the whole time: she holds nothing, there is no weapon and no object anywhere. No glow, no effects.'
DON['hoa_tieu4']['j1k'] = (12, 'Mimes a throw with an imaginary disc: reaches up over the right shoulder to the back, brings the right '
                                'hand forward and holds it at shoulder height as if holding a big disc flat, swings the arm back, then '
                                'whips the arm forward in a fast throw, the hand opening at the release, follow-through with the open '
                                'hand stretched forward, then relaxes' + _KH)
CHUNG_RIENG['hoa_tieu4'] = ('The face, hair and outfit stay exactly the same. The disc is a flat solid pure bright green disc in every '
                            'frame, never another color. No trail, no glow, no sparks, no splash, no dust.')
CHUNG_RIENG[('hoa_tieu4', 'tay')] = ('The face, hair and outfit stay exactly the same. Both hands are EMPTY: no disc, no weapon, '
                                     'no object at all. No trail, no glow, no sparks, no dust.')
# 15/12 lần 3: phi tiêu thật, động tác liền mạch (user chê bản đĩa xanh dán phi tiêu là đơ); khung méo -> tools/dan_tieu4.py thay hình gốc
CHUNG_RIENG[('hoa_tieu4', 'j1r')] = ('The throwing star is one rigid flat golden object with four curved crescent blades and a red gem in the '
                                     'center, always the same shape and size as on her back: it never bends, grows, shrinks, blurs or changes '
                                     'shape. No trail, no glow, no flash, no sparks.')
DON['hoa_tieu4']['j1r'] = (12, 'One fast fluid throw, the body never stops moving: she reaches over the right shoulder and pulls the '
                               'throwing star off her back, at once draws it across her chest and cocks the arm far back behind her, '
                               'torso twisting away, weight on the back foot; then she steps forward and whips the arm forward and '
                               'releases the star flat; right after the release the hand is EMPTY and the star is gone out of the picture; '
                               'follow-through with the empty arm stretched forward, then she recovers to her stance')
SUA[('hoa_tieu4', 'j1r', 'south')] = ('She lifts it high beside her head, face-on with all 4 blades seen, then throws it at the '
                                      'viewer; it is gone at once, never bigger.')
for _d in ('j1', 'j2', 'j3', 'k'):     # đĩa xanh làm dấu chỗ phi tiêu -> tools/dan_tieu4.py thay bằng phi tiêu cố định
    DON['hoa_tieu4'][_d + 'd'] = (DON['hoa_tieu4'][_d][0], DON['hoa_tieu4'][_d][1].replace('big four-bladed throwing star', 'green disc')
                                  .replace('big throwing star', 'green disc').replace('the star', 'the disc').replace('The star', 'The disc'))

_T = 'She throws it at mid-animation; after that NO star anywhere (not in hand, not on back, no flash), only empty hands.'
for _d, _h in (('j1', 'south'), ('j2', 'south'), ('j3', 'east'), ('j3', 'north'), ('k', 'south')):
    SUA[('hoa_tieu4', _d, _h)] = _T
SUA[('hoa_tieu4', 'k', 'south')] = 'She throws it at mid-animation; then NO star anywhere and no flash, until she catches it in the last 3 frames.'


_Q = 'The fan stays a solid iron folding fan in his right hand in every frame, never water, never a white swoosh, never a ring of light.'
for _d, _hs in (('j1', ('east', 'south')), ('j3', ('east', 'north')), ('k', ('south', 'north'))):
    for _h in _hs: SUA[('thuy_quat_nam', _d, _h)] = _Q
SUA[('thuy_quat_nam', 'j1', 'south')] = _Q + ' It slashes diagonally down across his body toward the viewer.'
SUA[('thuy_quat_nam', 'j3', 'east')] = _Q + ' While spinning the fan stays a flat fan shape.'


def gen(nv, don, hs=HUONG):
    n, mo = DON[nv][don]
    hd = mo + '. ' + CHUNG_RIENG.get((nv, don), CHUNG_RIENG.get(nv, CHUNG)).format(vk=VK[nv])
    P = {h: hd for h in ('south', 'south-west', 'west', 'north-west', 'north', 'north-east', 'east', 'south-east')}
    for h in HUONG: P[h] = hd + ' ' + NHIN[h] + ' ' + SUA.get((nv, don, h), '')
    d = f'{G}{nv}/{don}'; os.makedirs(d, exist_ok=True)
    v = json.load(open(d + '/viec.json')) if os.path.exists(d + '/viec.json') else {'lan': 0, 'anim': {}, 'chon': {}}
    lan = v['lan'] + 1
    for _ in range(20):
        t = ai.mcp('animate_character', dict(character_id=cam(nv), mode='v3', frame_count=n, directions=hs,
                   animation_name=f'{don}_{lan}', action_description=hd, direction_prompts=P))
        if 'job_ids' in t: break
        if 'validation error' in t: raise SystemExit('LOI: ' + t[:400])
        print('cho:', t[:150].replace('\n', ' '), flush=True); time.sleep(30)
    v['lan'] = lan; v['anim'][str(lan)] = {'ten': f'{don}_{lan}', 'huong': hs, 'n': n + 1}
    for h in hs: v['chon'][h] = lan
    json.dump(v, open(d + '/viec.json', 'w'), indent=1)
    print(nv, don, 'lan', lan, hs, re.search(r'cost: [^\n]*', t).group(0), flush=True)


def gen_khoa(nv, don, h, dau, cuoi, n, mo, giu=True, mode='v3'):
    """v3 một hướng, khung đầu/khung đích là ảnh dáng (vd dáng quỳ, dáng ngửa cung) để ép đúng tư thế."""
    d = f'{G}{nv}/{don}'; os.makedirs(d, exist_ok=True)
    v = json.load(open(d + '/viec.json')) if os.path.exists(d + '/viec.json') else {'lan': 0, 'anim': {}, 'chon': {}}
    lan = v['lan'] + 1; hd = mo + '. ' + CHUNG_RIENG.get((nv, don), CHUNG_RIENG.get(nv, CHUNG)).format(vk=VK[nv]) + ' ' + NHIN[h] + ' ' + SUA.get((nv, don, h), '')
    q = dict(character_id=cam(nv), mode=mode, frame_count=n, directions=[h], animation_name=f'{don}_{lan}',
             action_description=hd[:1000], keep_first_frame=giu, custom_start_frame_url=ai.tai_len(dau))
    if cuoi: q['end_frame_url'] = ai.tai_len(cuoi)
    t = ai.mcp('animate_character', q)
    if 'job' not in t: raise SystemExit('LOI: ' + t[:500])
    v['lan'] = lan; v['anim'][str(lan)] = {'ten': f'{don}_{lan}', 'huong': [h], 'n': n + (1 if giu else 0)}; v['chon'][h] = lan
    json.dump(v, open(d + '/viec.json', 'w'), indent=1)
    m = re.search(r'cost: [^\n]*', t); print(nv, don, h, 'lan', lan, m.group(0) if m else t[:200], flush=True)


def chan_goc(im):
    """Bàn chân: hàng thấp nhất có >= 3 điểm đặc (bỏ chấm bụi lẻ), lấy giữa các điểm đó."""
    import numpy as np
    m = np.array(im.convert('RGBA'))[..., 3] > 127
    for y in range(m.shape[0] - 1, -1, -1):
        xs = np.nonzero(m[y])[0]
        if len(xs) >= 3: return float(xs.mean()), y
    return m.shape[1] / 2, m.shape[0] - 1


def noi(nv, don, spec, O=240):
    """Nối nhiều đoạn gen thành 1 đòn: spec = {hướng: [(đoạn, lần, [khung])...]}. Mỗi đoạn sau được dời để chân khung đầu
       của nó trùng chân khung cuối đoạn trước (các đoạn có khung ảnh khác cỡ nên không dời sẽ nhảy vị trí). Ô chung O x O.
       Đoạn có thêm (lx, ly) = độ lệch thật so với ảnh đoạn trước (đoạn gen từ đúng khung của đoạn trước): dời chính xác theo đó."""
    d = f'{G}{nv}/{don}'; shutil.rmtree(d + '/lan1', ignore_errors=True); n = {}
    for h, ds in spec.items():
        o = f'{d}/lan1/{h}'; os.makedirs(o); i = 0; truoc = None
        for s_, l_, ks, *lech in ds:
            fs = [Image.open(f'{G}{nv}/{s_}/lan{l_}/{h}/{k:02d}.png').convert('RGBA') for k in ks]
            if truoc is None:
                cx, cy = chan_goc(fs[0]); dx, dy = O / 2 - cx, O * 0.72 - cy
            else:
                (ax, ay), (bx, by) = truoc, chan_goc(fs[0]); dx, dy = ax - bx, ay - by
            if lech: dx, dy = cu_[0] - lech[0][0], cu_[1] - lech[0][1]
            dx, dy = int(round(dx)), int(round(dy)); cu_ = (dx, dy)
            for im in fs:
                t = Image.new('RGBA', (O, O)); t.paste(im, (dx, dy), im); t.save(f'{o}/{i:02d}.png'); i += 1
            cx, cy = chan_goc(fs[-1]); truoc = (cx + dx, cy + dy)
        n[h] = i
    json.dump({'lan': 1, 'anim': {'1': {'ten': don + '_ghep', 'huong': list(spec), 'n': max(n.values())}},
               'chon': {h: 1 for h in spec}, 'noi': spec}, open(d + '/viec.json', 'w'), indent=1)
    print(don, n)


def gen_xuong(nv, don, move, n, hs=HUONG, poses=None, mo=''):
    """Chế độ khung xương (skeleton-v3): động tác có sẵn của PixelLab (vd shoot_bow, kneel), tư thế đúng khớp."""
    d = f'{G}{nv}/{don}'; os.makedirs(d, exist_ok=True)
    v = json.load(open(d + '/viec.json')) if os.path.exists(d + '/viec.json') else {'lan': 0, 'anim': {}, 'chon': {}}
    lan = v['lan'] + 1; q = dict(character_id=cam(nv), mode='skeleton-v3', frame_count=n, directions=hs,
                                 animation_name=f'{don}_{lan}', action_description=mo or don, move=move)
    if poses: q['poses'] = poses
    t = ai.mcp('animate_character', q)
    if 'job_ids' not in t and 'job ' not in t: raise SystemExit('LOI: ' + t[:600])
    v['lan'] = lan; v['anim'][str(lan)] = {'ten': f'{don}_{lan}', 'huong': hs, 'n': n}
    for h in hs: v['chon'][h] = lan
    json.dump(v, open(d + '/viec.json', 'w'), indent=1)
    m = re.search(r'cost: [^\n]*', t); print(nv, don, 'lan', lan, 'xuong', hs, m.group(0) if m else t[:200], flush=True)


def tai(nv, don):
    d = f'{G}{nv}/{don}'; v = json.load(open(d + '/viec.json'))
    can = [(l, a) for l, a in v['anim'].items() if not all(os.path.exists(f"{d}/lan{l}/{h}/{a['n'] - 1:02d}.png") for h in a['huong'])]
    for k in range(60):
        t = ai.mcp('get_character', dict(character_id=cam(nv))); xong = {}
        for l, a in can:
            i = t.find(a['ten'] + ' '); seg = t[i:i + 3000].split('\n\n')[0] if i >= 0 else ''
            seg = re.split(r'\n\s{0,4}\S+ \S \d+ dir', seg)[0]
            u = {h: m.group(1) for h in a['huong'] for m in [re.search(rf'\n\s+{h}: (https://\S+?\{{i\}}\.png\?t=\d+)', seg)] if m}
            if len(u) == len(a['huong']): xong[l] = u
        if len(xong) == len(can): break
        if k % 4 == 0: print(f'{k * 15}s xong {len(xong)}/{len(can)}', flush=True)
        time.sleep(15)
    for l, u in xong.items():
        for h, url in u.items():
            p = f'{d}/lan{l}/{h}'; os.makedirs(p, exist_ok=True)
            for i in range(v['anim'][l]['n'] + 20):  # khung xương / pixminimax: chưa biết chắc số khung, tải tới khi hết
                for lan_ in range(5 if i < v['anim'][l]['n'] else 1):      # máy chủ đôi khi lỗi lẻ: thử lại
                    r = subprocess.run(['curl', '-s', '-f', '-L', '-m', '60', url.replace('{i}', str(i)), '-o', f'{p}/{i:02d}.png'])
                    if not r.returncode: break
                    time.sleep(3)
                if r.returncode:
                    if os.path.exists(f'{p}/{i:02d}.png'): os.remove(f'{p}/{i:02d}.png')
                    if i < v['anim'][l]['n']: raise SystemExit(f'thieu khung {h} {i}')
                    break
            v['anim'][l]['n'] = len([f for f in os.listdir(p) if f.endswith('.png')])
    json.dump(v, open(d + '/viec.json', 'w'), indent=1)
    soat(nv, don)


def soat(nv, don, K=2):
    d = f'{G}{nv}/{don}'; v = json.load(open(d + '/viec.json')); F = ImageFont.truetype('ui/phong_chu/ark_pixel_12.ttf', 12)
    n = max(a['n'] for a in v['anim'].values()); C = 128 * K
    W = Image.new('RGBA', (C * n, C * 3 + 20), (44, 40, 52, 255)); dr = ImageDraw.Draw(W)
    dr.text((4, 4), f'{nv} {don}  (ngang / xuống / lên)', font=F, fill=(255, 225, 150))
    for r, h in enumerate(HUONG):
        if h not in v["chon"]: continue
        p = f"{d}/lan{v['chon'][h]}/{h}"
        for i in range(n):
            if not os.path.exists(f'{p}/{i:02d}.png'): continue
            a = Image.open(f'{p}/{i:02d}.png').convert('RGBA'); a = a.resize((a.width * K, a.height * K), Image.NEAREST)
            W.paste(a, (i * C + (C - a.width) // 2, 20 + r * C + (C - a.height) // 2), a)
    W.save(d + '/soat.png'); print('soat', d + '/soat.png')


if __name__ == '__main__':
    c, nv, don = sys.argv[1:4]
    if c == 'gen': gen(nv, don, sys.argv[4].split(',') if len(sys.argv) > 4 else HUONG)
    elif c == 'tai': tai(nv, don)
    elif c == 'soat': soat(nv, don)


HE = {'kim_giao': 'moc', 'kim_giao_nu': 'moc', 'moc_cung': 'moc', 'moc_cung_nu': 'moc', 'moc_gay': 'moc', 'moc_gay_nam': 'moc', 'thuy_quat_nam': 'thuy'}
XOA_VANG = {'moc_cung', 'moc_gay', 'moc_gay_nam'}
XOA_SANG = {'moc_gay_nam': lambda x: x[..., 1] > 238,
            # đại đao nam: lông (232,216,168), chạm vàng (232,184,96): vệt vàng kem / lửa cam / trắng tinh sáng hơn (r >= 240) là AI vẽ thêm
            # đàn: sáng nhất trên người là vải kem (232,216,168): trắng tinh, vàng chói, lửa cam là AI vẽ thêm
            'tho_dan_nam': lambda x: (x[..., :3].min(2) >= 240) | ((x[..., 1] >= 236) & (x[..., 2] < 170)),
            'tho_dan_nu': lambda x: (x[..., :3].min(2) >= 240) | (x[..., 1] >= 236) | ((x[..., 1] >= 200) & (x[..., 2] < 100)),
            # thuy_quat_nam: KHÔNG lọc màu (15/12) - bộ lọc cũ khoét lỗ vào áo, quạt và dải nước
            # thép sáng nhất (219,219,221), lông (237,217,172), không có màu lam: trắng tinh / chớp vàng / tia lam là AI vẽ thêm
            'tho_riu': lambda x: (x[..., 3] < 230) | (x[..., :3].min(2) >= 228) | ((x[..., 1] >= 236) & (x[..., 2] < 200)) | (x[..., 2] > x[..., 0] + 28),
            # lông cổ áo (246,235,218), da (252,208,188): hiệu ứng AI vẽ thêm là trắng tinh, vàng nhạt, trắng ngả xanh
            'hoa_dai_dao_nu': lambda x: (x[..., 1] >= 238) | ((x[..., 1] >= 222) & (x[..., 2] < 200)) | (x[..., :3].min(2) >= 240) | ((x[..., 2] > x[..., 0]) & (x[..., :3].min(2) > 195))}   # màu sáng nhất của nhân vật còn kém kênh xanh lá 238: hạt lá chanh và vệt trắng AI vẽ thêm đều sáng hơn
XOA = {('moc_gay', 'j3', 'north'): {k: [(6, 62, 37, 100)] for k in range(10, 17)},
       ('kim_giao', 'j3', 'east'): {8: [(108, 40, 126, 87)], 9: [(108, 40, 126, 87)]}}   # nhân vật có màu xanh lam thật (áo choàng): không đổi xanh -> xám khi lọc
# xoá sạch mọi điểm ảnh trong vùng (hiệu ứng có màu giống nhân vật, lọc màu không tách được)
CHI_THAN = {}
XOA_HET = {('hoa_dai_dao_nu', 'j2', 'north'): {9: [(2, 44, 22, 66)], 10: [(4, 44, 22, 66)], 11: [(2, 40, 26, 72)]}}
# khói xám đen AI vẽ thêm: trong vùng, bỏ điểm ảnh xám (không màu) và tối
XOA_XAM = {('tho_riu', 'j3', 'south'): {k: [(0, 80, 60, 143)] for k in range(6, 15)}}
# mảng trắng tinh lớn hơn n điểm là nước/gió AI vẽ thêm (chỗ sáng trên người nhân vật chỉ là chấm nhỏ <= 11 điểm)
TRANG_LON = {}     # 15/12: bỏ thuy_quat_nam, lọc này khoét lỗ vào áo và quạt
# chỉ giữ khối liền lớn nhất (người + vũ khí): vệt chém, tia lửa AI vẽ rời ra ngoài thì bỏ
CHI_LON = {('hoa_dai_dao_nu', 'j3', 'east'): [7, 8, 9, 10, 11], ('hoa_dai_dao_nu', 'k', 'east'): [11, 12, 13, 14, 15],
           ('tho_riu', 'j1', 'south'): range(3, 10), ('tho_riu', 'j2', 'south'): range(6, 11), ('tho_riu', 'j3', 'south'): range(6, 14),
           ('tho_riu', 'k', 'south'): range(10, 16), ('tho_riu', 'k', 'north'): range(10, 16), ('tho_riu', 'k', 'east'): range(9, 15)}
BO = {('moc_gay', 'j3'): {'east': [8]},
      ('hoa_dai_dao_nu', 'j1'): {'east': [8, 9]},
      ('hoa_dai_dao_nu', 'j3'): {'east': [7, 8, 9]},
      ('tho_riu', 'j2'): {'east': [11, 12]},
      ('thuy_quat_nam', 'j1'): {'east': [10, 11, 12]},
      ('thuy_quat_nam', 'j3'): {'north': [11, 12]},
      ('hoa_dai_dao', 'j3'): {'east': [7, 8, 9], 'south': [8, 9]},
      ('tho_riu', 'j3'): {'east': [8, 9, 10]},
      ('moc_cung', 'j3'): {'north': [10, 11, 12, 13, 14]},
      ('moc_cung_nu', 'j1'): {'north': [6, 8, 9], 'south': [12]},
      ('moc_cung_nu', 'j3'): {'north': [11, 12, 13, 14, 15, 16]},
      ('moc_cung_nu', 'k'): {'east': [13], 'south': [5, 10, 11, 12]},
      ('kim_kiem_nam', 'j1'): {'east': [2], 'north': [2, 11]},
      ('kim_kiem_nam', 'j2'): {'east': [7], 'south': [10, 11]},
      ('kim_kiem', 'j2'): {'south': [1]},
      ('kim_giao', 'j3'): {'north': [10, 11]},
      ('kim_giao_nu', 'j1'): {'north': [10]},
      ('kim_giao_nu', 'j3'): {'east': [8, 9]},
      ('kim_giao_nu', 'k'): {'east': [15, 16]},
      ('kim_giao', 'k'): {'north': [3, 4]},
      ('kim_kiem', 'k'): {'east': [10], 'north': [7, 8, 9, 10, 11]},
      ('kim_kiem_nam', 'k'): {'east': [7], 'south': [8, 9, 10], 'north': [9, 11, 12, 13, 14, 15]}}     # khung hỏng bỏ đi (soát phóng to)
# vá viền vàng bị hở ở mép lưỡi (thép chạm thẳng ra nền trông như lẹm): (khung gốc) -> [(x, y, lấy màu từ x, y)]
VA = {('kim_kiem_nam', 'j1', 'east'): {0: [(118, 40, 118, 38), (118, 41, 118, 38), (118, 42, 118, 38)],
                                       1: [(104, y, 103, 30) for y in range(31, 39)] + [(95, 36, 95, 37), (105, 45, 105, 44)]
                                          + [(106, y, None, None) for y in (38, 39, 40)],
                                       12: [(121, 46, 121, 45)]}}
KHUNG0 = {'kim_kiem_nam': [(118, 40, 118, 38), (118, 41, 118, 38), (118, 42, 118, 38)]}   # khung đầu dáng gốc (mọi đòn, ngang)
VA[('kim_kiem_nam', 'k', 'east')] = {16: [(118, 50, 120, 49)]}


GIOT = {}


def xem(nv, don, ra=None):
    """Làm sạch (chấm lẻ, ánh xanh) + bỏ khung hỏng -> <don>/sach/<hướng>/NN.png, rồi ảnh động 3 hướng phóng 2 lần."""
    if nv == 'tho_riu' and don in ('j1', 'j2', 'j3', 'k'): raise SystemExit('Rìu nam: dùng tools/sua_riu_nam.py (bộ lọc màu ở đây làm vỡ lưỡi rìu)')
    import chieu_gen as cg
    d = f'{G}{nv}/{don}'; v = json.load(open(d + '/viec.json')); bo = BO.get((nv, don), {})
    ds = {}
    for h in HUONG:
        if h not in v["chon"]: continue
        p = f"{d}/lan{v['chon'][h]}/{h}"; q = f'{d}/sach/{h}'; os.makedirs(q, exist_ok=True)
        for f in os.listdir(q): os.remove(f'{q}/{f}')
        n = len([f for f in os.listdir(p) if f.endswith('.png')]); ds[h] = []
        for i in range(n):
            if i in bo.get(h, []): continue
            im = Image.open(f'{p}/{i:02d}.png').convert('RGBA')
            va = VA.get((nv, don, h), {}).get(i, []) or (KHUNG0.get(nv, []) if (i == 0 and h == 'east') else [])
            for x, y, sx, sy in va: im.putpixel((x, y), (0, 0, 0, 0) if sx is None else im.getpixel((sx, sy)))
            for x0, y0, x1, y1 in XOA.get((nv, don, h), {}).get(i, []):   # xoá vệt trắng AI vẽ thêm trong vùng
                for yy in range(y0, y1 + 1):
                    for xx in range(x0, x1 + 1):
                        c = im.getpixel((xx, yy))
                        if c[3] and min(c[:3]) > 150: im.putpixel((xx, yy), (0, 0, 0, 0))
            for x0, y0, x1, y1 in XOA_XAM.get((nv, don, h), {}).get(i, []):
                import numpy as np
                x = np.array(im).astype(int); v = x[y0:y1 + 1, x0:x1 + 1]
                v[(v[..., :3].max(2) - v[..., :3].min(2) < 14) & (v[..., :3].max(2) < 110), 3] = 0; im = Image.fromarray(x.astype(np.uint8))
            for x0, y0, x1, y1 in XOA_HET.get((nv, don, h), {}).get(i, []):
                im.paste((0, 0, 0, 0), (x0, y0, x1 + 1, y1 + 1))
            if i in CHI_THAN.get((nv, don, h), []):   # chỉ giữ khối lớn nhất (người + vũ khí): xoá đá vụn / chấm rời AI vẽ thêm
                import numpy as np; from scipy import ndimage
                x = np.array(im); l, n_ = ndimage.label(x[..., 3] > 0, structure=np.ones((3, 3)))
                if n_ > 1:
                    sz = ndimage.sum(x[..., 3] > 0, l, range(1, n_ + 1)); x[(l > 0) & (l != int(sz.argmax()) + 1), 3] = 0; im = Image.fromarray(x)
            if (nv, don, h) in GIOT:   # giữ người + giọt nước lơ lửng trong vầng trăng, xoá vụn rời khác; đổi vệt vung về đúng màu nước của đạn
                import numpy as np; from scipy import ndimage
                g = GIOT[(nv, don, h)]; x = np.array(im); l, n_ = ndimage.label(x[..., 3] > 0, structure=np.ones((3, 3))); c_ = ndimage.center_of_mass(l > 0, l, range(1, n_ + 1)); sz = ndimage.sum(l > 0, l, range(1, n_ + 1))
                for k in range(n_ if i >= g['tu'] else 0):
                    if k != int(sz.argmax()) and not (sz[k] >= 15 and np.hypot(c_[k][1] - g['cho'][0], c_[k][0] - g['cho'][1]) < 5): x[l == k + 1, 3] = 0
                if i in g['vet']:
                    b = np.abs(x[..., :3].astype(int)[:, :, None] - np.array(g['mau'])[None, None]).max(3).min(2) < 14; b &= x[..., 3] > 0
                    lb, m = ndimage.label(b); z = ndimage.sum(b, lb, range(1, m + 1)); e = ndimage.center_of_mass(b, lb, range(1, m + 1)); x[np.isin(lb, [k + 1 for k in range(m) if z[k] > 60 or (z[k] > 8 and e[k][1] > 115)]), :3] = (100, 200, 245)
                im = Image.fromarray(x)
            if nv in XOA_VANG:   # nhân vật không có màu vàng sáng nào: xoá tia lửa / quầng vàng AI vẽ thêm
                import numpy as np
                x = np.array(im).astype(int); vg = ((x[..., 3] > 0) & (x[..., 0] > 225) & (x[..., 2] < 135) & (x[..., 0] - x[..., 2] > 110)) | ((x[..., 3] > 0) & (x[..., 0] > 170) & (x[..., 1] < 70) & (x[..., 2] < 70))   # + chấm đỏ lạc
                x[vg, 3] = 0; im = Image.fromarray(x.astype(np.uint8))
            if nv in XOA_SANG and not (nv == 'hoa_dai_dao_nu' and '_' in don):   # đòn mới của đao nữ (j_lien...) có lửa thật: không lọc màu sáng
                import numpy as np
                x = np.array(im).astype(int); x[(x[..., 3] > 0) & XOA_SANG[nv](x), 3] = 0; im = Image.fromarray(x.astype(np.uint8))
            if HE.get(nv) == 'moc':   # giữ xanh đậm của áo, nhưng xoá chấm xanh sáng AI vẽ thêm
                import numpy as np
                x = np.array(im).astype(int); xs = (x[..., 3] > 0) & (x[..., 2] > 160) & (x[..., 0] < 120) & (x[..., 2] > x[..., 0] + 70)
                x[xs, 3] = 0; im = Image.fromarray(x.astype(np.uint8))
            if nv in TRANG_LON:
                import numpy as np; from scipy import ndimage
                x = np.array(im); w = (x[..., 3] > 0) & (x[..., :3].min(2) >= 240); lb, n = ndimage.label(w, np.ones((3, 3)))
                if n:
                    sz = ndimage.sum(w, lb, range(1, n + 1)); x[np.isin(lb, np.nonzero(sz > TRANG_LON[nv])[0] + 1), 3] = 0; im = Image.fromarray(x)
            if i in CHI_LON.get((nv, don, h), []):
                import numpy as np; from scipy import ndimage
                x = np.array(im); lb, n = ndimage.label(x[..., 3] > 0, structure=np.ones((3, 3)))
                if n > 1: x[lb != np.argmax(np.bincount(lb.ravel())[1:]) + 1, 3] = 0; im = Image.fromarray(x)
            im = cg.sach(im, HE.get(nv, 'kim')); im.save(f'{q}/{len(ds[h]):02d}.png'); ds[h].append(im)
    C = 256; F = ImageFont.truetype('ui/phong_chu/ark_pixel_12.ttf', 12); n = max(len(x) for x in ds.values()); anh = []
    for i in range(n):
        W = Image.new('RGB', (3 * C, C + 20), (40, 36, 48)); dr = ImageDraw.Draw(W)
        for k, h in enumerate(HUONG):
            dr.text((k * C + 100, 4), ('ngang', 'xuống', 'lên')[k], font=F, fill=(255, 225, 150))
            a = ds[h][min(i, len(ds[h]) - 1)].convert('RGBA'); a = a.resize((a.width * 2, a.height * 2), Image.NEAREST)
            W.paste(a, (k * C + (C - a.width) // 2, 20 + (C - a.height) // 2), a)
        anh.append(W.quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE))
    ra = ra or f'{d}/xem_{nv}_{don}.gif'
    anh[0].save(ra, save_all=True, append_images=anh[1:], duration=[70] * (n - 1) + [400], loop=0, disposal=1)
    print('gif', ra, {h: len(x) for h, x in ds.items()})


if __name__ == '__main__' and sys.argv[1] == 'xem':
    xem(sys.argv[2], sys.argv[3])


def gen_px(nv, don, hs, mo, n=12, sua=None):
    """pixminimax (15/12): giữ hình vũ khí tốt hơn v3, 1 lượt/hướng. Thêm 1 lần gen vào <don>/viec.json (chọn lần mới cho hs)."""
    sua = sua or {}
    P = {h: mo for h in ('south', 'south-west', 'west', 'north-west', 'north', 'north-east', 'east', 'south-east')}
    for h in HUONG: P[h] = mo + ' ' + NHIN[h] + ' ' + sua.get(h, '')
    d = f'{G}{nv}/{don}'; os.makedirs(d, exist_ok=True)
    v = json.load(open(d + '/viec.json')) if os.path.exists(d + '/viec.json') else {'lan': 0, 'anim': {}, 'chon': {}}
    lan = v['lan'] + 1
    t = ai.mcp('animate_character', dict(character_id=cam(nv), mode='pixminimax', frame_count=n, directions=hs,
               animation_name=f'{don}_{lan}', action_description=mo, direction_prompts=P,
               subject_description=MO_NV.get(nv)))
    if 'job' not in t: raise SystemExit('LOI: ' + t[:400])
    v['lan'] = lan; v['anim'][str(lan)] = {'ten': f'{don}_{lan}', 'huong': hs, 'n': 4}   # số khung pixminimax không cố định
    for h in hs: v['chon'][h] = lan
    json.dump(v, open(d + '/viec.json', 'w'), indent=1)
    print(nv, don, 'lan', lan, hs, (re.search(r'cost: [^\n]*', t) or re.search('.*', t)).group(0), flush=True)


MO_NV = {'hoa_tieu4': 'a young woman warrior in red and gold armor holding a golden four-bladed throwing star'}
NEM = ('Throws the throwing star with the right hand in one fast fluid motion: winds the arm back with the star, turning the '
       'torso, steps forward and whips the arm forward, releasing the star; right after the release the hand is EMPTY and the '
       'star has flown out of the picture; follow-through with the empty arm stretched forward, then recovers to stance. '
       'The star is a rigid flat golden object with four curved crescent blades and a red gem, always the same shape and size. '
       'No trail, no glow, no flash.')

# Hỏa tiêu nữ J (pixminimax): bỏ khung vệt sáng lúc ném; xuống: bỏ các khung AI vẽ phi tiêu bay qua chân (game tự vẽ phi tiêu bay)
BO[('hoa_tieu4', 'nem_px')] = {'east': [5], 'north': [7], 'south': [6, 7, 8, 9, 10, 11]}
NEM_MUOT = ('A smooth, fluid, flowing throw with the whole body: she bends her knees and sinks low, twists the hips and shoulders '
            'away and swings the big throwing star back in a wide arc behind her, hair and skirt swaying; then she pushes off the '
            'back foot, steps forward, uncoils the hips and whips the arm through in a long sweeping arc and releases the star; '
            'right after the release the hand is EMPTY and the star has flown out of the picture; the momentum carries her '
            'forward into a follow-through with the empty arm stretched out, hair and ribbons still flowing, then she settles '
            'gently back into her stance. The star is a rigid flat golden object with four curved crescent blades and a red '
            'gem, always the same big size and shape. No trail, no glow, no flash.')
# J mượt (nem_muot): bỏ khung vòng sáng lúc ném. Xuống = lan9: lan3 khung 0-7 (lấy đà) + nem_s khung 7-12 (gen nối tới dáng tay không)
BO[('hoa_tieu4', 'nem_muot')] = {'east': [9, 10], 'north': [9, 10]}
# xuống = lan9: noi('j1_xuong') = nem_muot lan3 khung 0-7 + nem_s lan2 khung 7-20, khớp chân (nem_s ra khung ảnh khác cỡ)
NEM_JJ = ('A smooth, fluid, powerful overhead throw with the whole body: she grips the big throwing star with both hands, '
          'sinks low on bent knees, then rises and swings it up in a wide arc high above her head, arching her back, hair and '
          'skirt swaying; then she steps forward and brings both arms down and forward hard in one long sweeping motion and '
          'releases the star; right after the release both hands are EMPTY and the star has flown out of the picture; the '
          'momentum bends her forward into a deep follow-through, hair and ribbons flowing, then she slowly straightens and '
          'settles back into her stance. The star is a rigid flat golden object with four curved crescent blades and a red '
          'gem, always the same big size and shape. No trail, no glow, no flash.')
# JJ mượt: bỏ khung vòng sáng / phi tiêu dưới chân. Xuống = lan9: noi('jj_xuong') = jj_muot lan1 khung 0-8 + jj_s lan1 khung 9-20
BO[('hoa_tieu4', 'jj_muot')] = {'east': [7], 'north': [8, 9]}
XOA_HET[('hoa_tieu4', 'jj_muot', 'north')] = {10: [(0, 0, 96, 20)], 11: [(0, 0, 96, 20)]}   # chấm phi tiêu bay xa (game tự vẽ)
NEM_JJJ = ('A smooth, fluid spinning throw with the whole body: holding the big throwing star out to the side at arm\'s length, she '
           'pivots on one foot and spins her whole body once all the way around, hair, skirt and ribbons swirling outward with '
           'the spin; coming out of the spin she lunges forward low and slings the star forward with a wide sweeping arm and '
           'releases it; right after the release her hand is EMPTY and the star has flown out of the picture; she ends in a low '
           'crouch with the empty arm stretched forward, hair settling, then slowly rises back into her stance. The star is a '
           'rigid flat golden object with four curved crescent blades and a red gem, always the same big size and shape. No '
           'trail, no glow, no flash.')
# JJJ mượt: lên = lan3; xuống = lan9: noi('jjj_xuong') = jjj_muot lan1 khung 0-8 + jjj_s lan1 khung 4-8,10,12..20
BO[('hoa_tieu4', 'jjj_muot')] = {'east': [8], 'north': [5, 6, 7]}
XOA_HET[('hoa_tieu4', 'jjj_muot', 'north')] = {k: [(0, 0, 96, 22)] for k in (8, 9, 10)}   # phi tiêu bay xa (game tự vẽ)
NEM_K = ('A smooth, fluid, mighty throw and catch with the whole body: she sinks low on bent knees, coils her body and swings the '
         'big throwing star far back with the arm fully stretched, hair and skirt swaying; then she lunges forward with all her '
         'strength and hurls the star forward, releasing it; right after the release her hand is EMPTY and the star has flown '
         'out of the picture; she holds the pose with the empty arm stretched straight forward, open hand waiting, for several '
         'frames while her hair and ribbons settle; then the star comes back into her open hand, she catches it, swings it '
         'around once to her side and settles back into her stance holding it. The star is a rigid flat golden object with '
         'four curved crescent blades and a red gem, always the same big size and shape. No trail, no glow, no flash.')
# K mượt (ném, vươn tay chờ, bắt lại): bỏ khung vệt sáng lúc ném / lúc phi tiêu bay về
BO[('hoa_tieu4', 'k_muot')] = {'east': [7], 'south': [5, 6, 15, 16], 'north': [7]}


def nam_hoa(t):
    """Lời dặn Hỏa tiêu nữ -> Hỏa tiêu nam (he/his, phi tiêu sắt đen viền đỏ)."""
    import re as _re
    t = _re.sub(r'\bshe\b', 'he', t); t = _re.sub(r'\bShe\b', 'He', t); t = _re.sub(r'\bher\b', 'his', t)
    t = t.replace('golden object with four curved crescent blades and a red gem',
                  'black iron object with four pointed blades with red edges')
    return t.replace(', hair, skirt and ribbons', ', hair and ribbons').replace('hair and skirt', 'hair and sash')


MO_NV['hoa_tieu4_nam'] = 'a young masked male ninja warrior in black and red holding a big black iron four-bladed throwing star'
VK['hoa_tieu4_nam'] = 'four-bladed black iron throwing star with red edges'

# Hỏa tiêu nam J: bỏ vệt lửa lúc ném; xuống = lan9: noi('j1_xuong') = nem_muot lan1 khung 0-8 + nem_s lan1 khung 11-20
BO[('hoa_tieu4_nam', 'nem_muot')] = {'east': [11], 'north': [9, 10, 11]}
# Hỏa tiêu nam JJ: xuống = lan9: noi('jj_xuong') = jj_muot lan1 khung 0-7 + jj_s lan3 khung 4,5,6,7,8,10..20 cách 1
BO[('hoa_tieu4_nam', 'jj_muot')] = {'east': [11], 'north': [8]}
# Hỏa tiêu nam JJJ: xuống = lan9: noi('jjj_xuong') = jjj_muot lan1 khung 0-8 + jjj_s lan1 khung 4-8,10..20 cách 1
BO[('hoa_tieu4_nam', 'jjj_muot')] = {'east': [3, 5, 9, 18, 19, 20], 'north': [3, 8]}     # ngang 18-20: phi tiêu lại hiện trên tay
XOA_HET[('hoa_tieu4_nam', 'jjj_muot', 'east')] = {10: [(116, 70, 128, 94)]}
XOA_HET[('hoa_tieu4_nam', 'jjj_muot', 'north')] = {9: [(104, 24, 132, 46)], 10: [(74, 12, 117, 27)]}
# Hỏa tiêu nam K: lan1 cả 3 hướng; bỏ khung phi tiêu dẹt/vệt đỏ, xóa chấm bay xa
BO[('hoa_tieu4_nam', 'k_muot')] = {'east': [4, 13], 'south': [5], 'north': [6, 15, 17]}     # 13, 15: nửa phi tiêu cụt ở mép ảnh
XOA_HET[('hoa_tieu4_nam', 'k_muot', 'east')] = {5: [(120, 56, 128, 82)]}
XOA_HET[('hoa_tieu4_nam', 'k_muot', 'south')] = {6: [(106, 122, 128, 136)]}

# Thổ rìu nữ làm lại 15/12 (pixminimax, state "Cam riu" cầm rìu to hai tay)
MO_NV['tho_riu_nu'] = 'a young woman warrior in gold armor with white fur collar holding a big golden battle axe in both hands'
VK['tho_riu_nu'] = 'big battle axe: wide curved steel blade and a spike on a gold head, long wooden haft with gold bands'
RIU_VK = (' The axe is rigid: always the same big size and shape, the wide curved steel blade and gold head never bend or stretch, '
          'both hands stay on the haft. No trail, no glow, no flash, no dust, no rocks, no cracks.')
RIU_J = ('A smooth, fluid, heavy diagonal chop with the whole body: she shifts her weight back, bends her knees and lifts the big axe '
         'high above her shoulder, hair and braid swaying; then she steps forward, twists the hips and swings the axe down across '
         'her body in a long powerful arc so the blade cuts to low in front; the weight of the axe carries her into a deep '
         'follow-through, braid and fur collar still swinging, then she lifts the axe back and settles gently into her ready stance.' + RIU_VK)
# Thổ rìu nữ J: ngang lan2, xuống lan1, lên lan3; AI cứ vẽ đá vụn lúc chém -> bỏ khung vệt/đá dính lưỡi, chỉ giữ khối người+rìu
BO[('tho_riu_nu', 'j_muot')] = {'east': [6, 7], 'south': [5, 6, 7], 'north': [6, 7, 8, 9, 10]}
CHI_THAN[('tho_riu_nu', 'j_muot', 'east')] = list(range(7, 13))
CHI_THAN[('tho_riu_nu', 'j_muot', 'south')] = list(range(8, 17))
CHI_THAN[('tho_riu_nu', 'j_muot', 'north')] = list(range(11, 17))
RIU_JJ = ('A smooth, fluid, heavy horizontal sweep with the whole body: she pulls the big axe back to one side at waist height, '
          'bends her knees and coils her hips and shoulders, braid swaying; then she steps forward and uncoils, swinging the axe in a '
          'wide flat arc at waist height across the front to the other side; the weight of the axe pulls her body around into a long '
          'follow-through, braid and fur collar swinging, then she brings the axe back and settles gently into her ready stance. '
          'The axe stays at waist height in the air the whole time and never touches the ground.' + RIU_VK)
# Thổ rìu nữ JJ lan1: bỏ khung rìu nghiêng thành đường mảnh / quay ra sau lưng, bỏ khung vệt chém
BO[('tho_riu_nu', 'jj_muot')] = {'north': [9, 10]}     # ngang = lan9: noi('jj_ngang') = jj_muot lan1 0-5 + jj_e lan1 0,4,6-15,17,20 lệch (36,30) (gen lại, hết cụt và hết rìu méo)
#     # xuống = lan9: noi('jj_xuong') = jj_muot lan1 0,2,3,6-9 + jj_s lan1 (gen lại trên khung ảnh 200: bản đầu cụt lưỡi rìu)
RIU_JJJ = ('A smooth, fluid, mighty overhead chop with the whole body: she grips the big axe with both hands, sinks low on bent knees, '
           'then rises and lifts it high above her head, arching her back, braid swinging; she steps forward and brings the axe straight '
           'down in a huge vertical chop, crouching deep with the weight; the chop stops at knee height in the air in front of her and '
           'she holds the crouched impact pose for a moment, braid and fur settling; then she lifts the axe back and settles gently into '
           'her ready stance. The ground stays clean: no rocks, no pebbles, no cracks.' + RIU_VK)
# Thổ rìu nữ JJJ lan1: bỏ khung vệt chém / đá dính lưỡi rìu, chỉ giữ khối người+rìu ở các khung sau
BO[('tho_riu_nu', 'jjj_muot')] = {'east': [5, 6, 7, 8], 'south': [6, 7, 8, 9, 10], 'north': [5, 6, 7]}
CHI_THAN[('tho_riu_nu', 'jjj_muot', 'east')] = list(range(9, 14))
CHI_THAN[('tho_riu_nu', 'jjj_muot', 'south')] = list(range(10, 15))
CHI_THAN[('tho_riu_nu', 'jjj_muot', 'north')] = list(range(8, 14))
RIU_K = ('A smooth, fluid, mighty finishing move with the whole body: holding the big axe out low with both hands, she spins her whole '
         'body once all the way around, braid and fur swirling outward; coming out of the spin she lifts the axe high above her head, '
         'leaps a little and slams it straight down in front of her with all her strength, dropping to one knee on the impact; the blade '
         'stops just above the ground; she holds the kneeling impact pose for several frames while her braid settles, then stands up and '
         'returns gently to her ready stance. The ground stays clean: no rocks, no pebbles, no cracks.' + RIU_VK)
# Thổ rìu nữ K lan1 cả 3 hướng (lên gen lại 2 lần lan2/lan3 vẫn thấy rìu nghiêng thành đường mảnh khi bổ từ sau lưng -> giữ lan1)
BO[('tho_riu_nu', 'k_muot')] = {'east': [7, 8, 9, 10], 'south': [2, 7, 8, 9], 'north': [2, 3, 6]}
CHI_THAN[('tho_riu_nu', 'k_muot', 'east')] = list(range(10, 17))
CHI_THAN[('tho_riu_nu', 'k_muot', 'south')] = list(range(10, 17))
CHI_THAN[('tho_riu_nu', 'k_muot', 'north')] = list(range(7, 17))

# Trúng đòn / ngã làm lại 15/12 từ bản cầm vũ khí trên tay (bản cũ vũ khí nằm sau lưng): thư mục trung2, nga2, chỉ hướng ngang
def trung_nga(nv, vk, ten='She'):
    o = {'She': 'her', 'He': 'his'}[ten]
    giu = (f' {ten} never lets go of the {vk}: it stays in {o} hand the whole time, rigid, always the same big size and shape. '
           'No attacker visible, no flash, no impact star, no blood, no glow, no trail, no dust, no rocks.')
    gen_px(nv, 'trung2', ['east'], f'Gets hit hard by a blow from the front: the body jerks backward, the head snaps back, {o} knees bend, '
           f'{ten.lower()} staggers one step back still holding the {vk}, hair swinging, then steadies in a pained hunched pose.' + giu, n=12)
    gen_px(nv, 'nga2', ['east'], f'Knocked out by a heavy blow: the body jerks back, the knees give way, {ten.lower()} drops to the knees, '
           f'collapses and ends lying flat and motionless on the ground, the {vk} lying on the ground in {o} hand right beside the body.' + giu, n=12)

# Thủy trượng nam (15/12): trượng bạc đầu rồng ngậm ngọc, cầm hai tay (cam_truong_id)
MO_NV['thuy_truong'] = 'a young man in a blue and white robe holding a long silver staff with a dragon head and a white pearl'
VK['thuy_truong'] = 'long straight silver staff with a silver dragon head holding a white pearl'
TRUONG_VK = (' The staff is rigid and straight: always the same length, the dragon head and pearl always the same big size and shape, never '
             'bending. One hand always grips it. No trail, no glow, no flash, no water, no dust, no rocks.')
TRUONG_J = ('A smooth, fluid staff strike with the whole body: he shifts his weight back, bends his knees and draws the dragon head of the '
            'staff back over his shoulder, hair ribbon and sleeves swaying; then he steps forward, twists the hips and swings the dragon head '
            'in a long fast diagonal arc down across the front, arms stretched out; the swing carries him into a low flowing follow-through, '
            'robe and ribbon still moving, then he brings the staff back and settles gently into his ready stance.' + TRUONG_VK)
HE['thuy_truong'] = 'thuy'
# Thủy trượng J lan1: vệt sáng ở khung vung nhờ PixelLab xoá (tools/xoa_vet.py); bỏ khung vệt mảnh, khung quay mặt ra trước ở hướng lên, khung đứng chờ
BO[('thuy_truong', 'j_muot')] = {'east': [4, 9], 'south': [4]}     # lên = lan9: j_muot lan1 0,3-8 + jj_n lan2 9-16 + j_phep lan1 13-19 (cú cũ chúc trượng xuống, ngược hướng đạn)
CHI_THAN[('thuy_truong', 'j_muot', 'south')] = list(range(10, 14))

# Thủy trượng là hệ ĐÁNH XA (user nhắc 15/12): J = phóng trượng tới trước bắn 1 cầu nước (j_phep); cú vung j_muot dùng cho JJ (hất 3 cầu nước)
TRUONG_PHEP = ('A smooth, fluid ranged spell cast with the staff, whole body moving: he shifts his weight back, bends his knees and pulls the '
               'staff back to his hip with both hands, sleeves and ribbon swaying; then he steps forward and thrusts the dragon head straight '
               'out in front at chest height, both arms stretched, pointing it at a far target; a small recoil pushes the staff and his '
               'shoulders back, robe and ribbon fluttering, then he draws the staff in and settles gently into his ready stance.' + TRUONG_VK)
# J phép: xuống = lan9 nối j_phep lan1 0-3 (lấy đà) + jp_s lan1 (gen khoá khung đầu/cuối, có thu trượng về)
BO[('thuy_truong', 'j_phep')] = {'east': [4, 9, 19], 'north': [5, 10, 19]}
CHI_THAN[('thuy_truong', 'j_phep', 'south')] = list(range(4, 10))
# JJ bản ráp (jj_lien): khung 0 = thế đứng (chỉ để canh chân / bấm J muộn), từ khung 1 là đoạn nối từ thế phóng của J (noi12_*) rồi tới cú vung.
# J (j_phep) khung bắn ngang 5 / xuống 4 / lên 6 -> JJ vào từ khung 1 (ngang, xuống), khung 2 (lên)
CHI_THAN[('thuy_truong', 'jj_lien', 'south')] = [8, 9, 10, 11]
# JJJ Thủy trượng: gen khoá đầu = khung JJ bị cắt (trúng + 2), cuối = thế đứng; giơ trượng cao, nện đuôi trượng xuống đất (cột nước game tự làm)
TRUONG_JJJ = ('From this pose he swings the staff up with both hands, stretches tall on his toes and lifts the whole staff high and upright above '
              'him, dragon head on top, robe and ribbon floating; then he drops his weight, bends both knees deep and slams the bottom end of '
              'the upright staff straight down onto the ground right in front of his feet, dragon head still on top; he holds the low strong '
              'stance, hair and sleeves falling after him, then rises slowly and settles into his calm ready stance with the staff held diagonally')
CHUNG_RIENG[('thuy_truong', 'jjj_muot')] = ('The staff is rigid and straight, always the same length, the dragon head and pearl always the same '
              'big size and shape. No trail, no glow, no water, no splash, no dust, no rocks, no cracks. He stays in place, same size.')
# JJJ ráp (jjj_lien): khung 0 = thế đứng, từ 1 = nối từ JJ; nện ở khung 7 (lên: 6). Nguồn noi12_* (nhấc trượng) + jjj_muot lan8 (đã xoá nước/đá/nứt AI vẽ thêm)
CHI_THAN[('thuy_truong', 'jjj_lien', 'south')] = [11, 12, 13, 14]
# K Thủy trượng "Thủy Lao" (15/12): quay trượng qua đầu, bay nhẹ lên giữ trượng cao, đáp xuống chĩa đầu rồng tới trước (lúc đó bong bóng nhốt quái)
TRUONG_K = ('From his calm stance he crouches and swings the staff in one big smooth circle beside him and up over his head, then springs lightly '
            'off the ground and hangs in the air for a moment with the staff raised high in one hand, robe, sleeves and ribbon billowing wide; '
            'then he drops down into a deep wide stance and points the dragon head {huong}, the free hand thrown out behind him for balance; '
            'he holds this powerful pose for a moment, then stands up slowly and settles back into his calm ready stance')
TRUONG_K_HUONG = {'east': 'straight out to the front at chest height with a fully stretched arm',
                  'south': 'down toward the front right of the picture with a fully stretched arm',
                  'north': 'away up to the top right with a fully stretched arm, seen from behind the whole time, his face never visible'}
CHUNG_RIENG[('thuy_truong', 'k_muot')] = ('The staff is rigid and straight, always the same length, the dragon head and pearl always the same big '
            'size and shape. No trail, no glow, no water, no splash, no dust, no rocks, no cracks. Same body size, never turns around.')
# K ráp (k_lien): bỏ khung dính vệt/nước AI vẽ thêm, mượn 1 khung giơ trượng của JJJ; thả phép ở khung ngang 8, xuống 8, lên 7
CHI_THAN[('thuy_truong', 'k_lien', 'east')] = list(range(8, 12)); CHI_THAN[('thuy_truong', 'k_lien', 'south')] = list(range(8, 11)); CHI_THAN[('thuy_truong', 'k_lien', 'north')] = list(range(7, 12))
BO[('thuy_truong', 'k_lien')] = {'south': [8]}      # còn dính giọt nước + bụi

# Thủy trượng nữ (15/12): đánh xa, trượng trăng khuyết ôm giọt nước, dáng uyển chuyển hơn nam. Gen khoá đầu/cuối = thế đứng, khung 152 (rẻ).
HE['thuy_truong_nu'] = 'thuy'
MO_NV['thuy_truong_nu'] = 'a young woman in a blue and white flowing dress holding a long silver staff with a crescent moon and a blue water drop'
VK['thuy_truong_nu'] = 'long straight slender silver staff topped by a big silver crescent moon with a blue water drop inside and a teal tassel'
NU_TRUONG = ('The staff is rigid and straight, always the same length, the crescent moon and water drop always the same big size and shape. '
             'No trail, no glow, no water, no splash, no dust, no rocks. She stays in place, same body size, never turns around.')
NU_HUONG = {'east': 'straight out to the front (right side of the picture) at chest height',
            'south': 'down toward the front right of the picture',
            'north': 'away up to the top right of the picture, seen from behind the whole time, her face never visible'}
NU_J = ('A graceful ranged water spell: from her calm stance she sways back, knees soft, and draws the staff back beside her hip with a small '
        'turn of the waist, long hair, sleeves and ribbons swinging; then she glides half a step forward and stretches one arm out, pointing '
        'the crescent moon {huong}, her other hand opening elegantly behind her; she holds the pointing pose for a moment while her hair, dress '
        'and ribbons float forward, then draws the staff back in and settles softly into her calm stance')


def gen_dung(nv, don, mo, huong, chung, n=20, o=152, hs=HUONG):
    """Gen 1 đòn khoá khung đầu = khung cuối = thế cầm vũ khí (rotations của cam_id). Mỗi hướng 1 lần gen (lan 1, 2, 3)."""
    from don_ghep import chan
    d = f'{G}{nv}/'; os.makedirs(d + 'khoa', exist_ok=True); st = open(d + 'cam_id.txt').read().strip()[:8]
    import glob
    r = glob.glob(f'{d}st_{st}/dl/*/rotations')[0] if len(glob.glob(f'{d}st_{st}/dl/*/rotations')) == 1 else f'{d}st_{st}/dl/Cam_truong_to/rotations'
    CHUNG_RIENG[(nv, don)] = chung
    for h in hs:
        a = Image.open(f'{r}/{h}.png').convert('RGBA'); cx, cy = chan(a); t = Image.new('RGBA', (o, o)); t.paste(a, (o // 2 - cx, int(o * .86) - cy), a); t.save(d + f'khoa/{don}_{h}.png')
        gen_khoa(nv, don, h, d + f'khoa/{don}_{h}.png', d + f'khoa/{don}_{h}.png', n, mo.format(huong=huong[h]), mode='pixminimax')
# J nữ: ngang lan1, xuống lan2, lên lan4 (lan3 mất tay áo). Bắn ở khung ngang 6, xuống 5, lên 5
BO[('thuy_truong_nu', 'j_phep')] = {'east': [4, 10, 12, 19], 'south': [4, 7, 8, 14], 'north': [4, 10, 12, 15]}
# J nữ LÀM LẠI 15/12 (user: "chả khác gì nam"): múa trăng j_trang - nâng trăng quá đầu, đứng 1 chân, quét vòng xuống thế quỳ thấp, đạn lưỡi nước trăng khuyết (vfx_trang_nu.py).
# j_phep cũ không dùng. Bắn ở khung sạch: ngang 6, xuống 6, lên 6
BO[('thuy_truong_nu', 'j_trang')] = {'east': [3, 5, 10, 11, 12], 'south': [3, 5, 9, 10, 11], 'north': [2, 4, 6, 8]}
GIOT[('thuy_truong_nu', 'j_trang', 'east')] = dict(cho=(122, 130), tu=8, vet=(7, 8, 9), mau=[(79, 154, 224), (87, 150, 214), (69, 143, 218)])
GIOT[('thuy_truong_nu', 'j_trang', 'south')] = dict(cho=(152, 139), tu=8, vet=(7, 8), mau=[(113, 200, 195), (104, 203, 221), (122, 206, 200)])
GIOT[('thuy_truong_nu', 'j_trang', 'north')] = dict(cho=(126, 101), tu=99, vet=(10,), mau=[(97, 205, 250), (110, 215, 253), (96, 174, 213)])
# JJ nữ (jj_xoay): từ thế quỳ của J bật dậy xoay 1 vòng, vung trăng lên cao; 3 lưỡi trăng bay nối nhau. Khung 0 = thế đứng (canh chân), 1.. nối thẳng J khung 8.
# ngang lan1 (khung 11 đã nhờ AI xoá cánh nước dưới chân), xuống lan2, lên lan4. Tung ở khung sạch: ngang 8, xuống 6, lên 5
BO[('thuy_truong_nu', 'jj_xoay')] = {'east': [7, 8, 9, 14, 16, 18, 23], 'south': [7, 9, 12, 13, 15, 22, 23], 'north': [2, 3, 4, 5, 11, 12, 13, 17, 19, 23]}
GIOT[('thuy_truong_nu', 'jj_xoay', 'east')] = dict(cho=(69, 59), tu=12, vet=())
GIOT[('thuy_truong_nu', 'jj_xoay', 'south')] = dict(cho=(83, 62), tu=7, vet=())
GIOT[('thuy_truong_nu', 'jj_xoay', 'north')] = dict(cho=(0, 0), tu=10, vet=())
# JJJ nữ (jjj_song): từ thế trăng cao của JJ bay lên lơ lửng, giáng xuống cắm trượng thẳng xuống đất, quỳ 1 gối dang tay gọi sóng cuộn (vfx_song_nu.py). Khung 0 = thế đứng.
# ngang lan1, xuống lan2, lên lan3. Cắm trượng ở khung sạch: ngang 6, xuống 7, lên 6. Lên bỏ 17-22: tay bạc màu
BO[('thuy_truong_nu', 'jjj_song')] = {'east': [3, *range(14, 21)], 'south': [3, 5, *range(15, 21)], 'north': [3, *range(14, 23)]}
# K nữ (k_lien, ráp từ k_bay): bay lên lơ lửng, giơ trăng trên cao, xoè tay điều khiển ngục nước (thuy_lao_bong.gd dùng chung với nam), tóc áo bồng như dưới nước.
# Thả phép ở khung 6 cả 3 hướng; lặp lúc giữ: ngang 8-15, xuống 7-13, lên 7-14. Lên = lan4 (lan3 sai màu tay áo), đoạn bay lên = đoạn hạ xuống đảo ngược
K_NU = {'east': [('k_bay', 1, [0, 1, 2, 3, 4, 5, 6, *range(7, 16), 25, 26, 27, 28])],
        'south': [('k_bay', 2, [0, 1, 2, 3, 4, 5, 6, *range(14, 21), 24, 25, 26, 27, 28])],
        'north': [('k_bay', 4, [24, 22, 20, 19, 18, 0, 1, 10, 11, 12, 13, 14, 7, 8, 9, 18, 19, 20, 22, 24])]}
# KHÔNG dùng CHI_THAN cho nữ: giọt nước trong vầng trăng lơ lửng, sẽ bị xoá mất

# Thủy quạt nữ làm lại 15/12: quạt TRÒN lụa vẽ sóng (bản cũ cầm quạt xếp, không khớp hình đi lại). Đánh gần, múa mềm, đường quạt hất từ dưới lên (nam: quạt xếp sắt, đâm ngang).
HE['thuy_quat'] = 'thuy'
MO_NV['thuy_quat'] = 'a young woman in a blue and white flowing dress with a flower hairpin, holding a large round cream silk fan painted with blue waves'
VK['thuy_quat'] = 'large round cream silk fan painted with blue ocean waves, with a thin dark wooden rim, a short dark wooden handle and a teal tassel'
QUAT_NU = ('The fan is a rigid flat round disc on a short handle, always the same big size and the same wave painting, it never folds and never bends; she never lets go of it. '
           'No trail, no glow, no water, no wind lines, no splash, no dust, no rocks. She stays in place, same body size.')
