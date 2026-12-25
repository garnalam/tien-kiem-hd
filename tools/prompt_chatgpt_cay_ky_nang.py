"""Tao trang prompt ChatGPT cho cay ky nang: gen_ai/chatgpt_cay_ky_nang/PROMPT_CHATGPT.html
   python tools/prompt_chatgpt_cay_ky_nang.py   (anh ref: tools/ref_chatgpt_cay_ky_nang.ps1)
   Sua noi dung chieu o bang P ben duoi roi chay lai."""
import base64, html, json, os

# ma, ten, vu khi, mau he, 5 chieu nam, 5 chieu nu (None = giong), trai, phai ; moi huong: ten, mau, y chinh, 5 bien chieu, 4 nang cao, tranh
P=[
('kiem','Kiếm','straight sword','gold',None,None,
 ('Ảnh Kiếm','violet','one swordsman becomes many shadow copies',None,
  ['a swordsman emblem: one solid body and two violet shadows behind it in a circle','one violet shadow twin stepping out of a cracked mirror','five thin ghost blades striking the same point from five sides','a dark violet crescent slash filled with many silhouettes of the same swordsman'],
  'She lunges forward in a low, fast sword draw. Three translucent violet after-images of herself split off behind her, with violet speed streaks'),
 ('Kiếm Tiên','gold','flying swords controlled from a distance',None,
  ['a sword emblem: one upright golden sword inside a ring of eight small swords','a swordsman standing on one huge flying sword','a fan of nine golden swords opening like wings','one gigantic golden sword falling through a ring of clouds'],
  'She stands calm and upright with one hand raised. A great lotus made of glowing golden swords opens behind her')),
('thuong','Thương','long spear','gold and steel blue',
 ['a spear thrust so fast it pierces a row of clouds','a whole row of ghost spears stabbing forward together','a thrown spear turning into a flying golden dragon and curving back','a spear falling straight down from the sky with a crater of light','a huge golden dragon head bursting upward out of a spear tip'],
 ['a spear spinning in the air with a swallow-like trail','spear tips opening like a fan of peacock feathers','a silver hawk diving with a spear in its claws','a flock of wild geese turning into a rain of spears','a golden phoenix with open wings rising out of a spear tip'],
 ('Long Kỵ','blue','charging through enemy lines like a dragon',
  ['a spear charge leaving a blue dragon trail','two rows of blue ghost spears','a blue dragon coiled around a flying spear','a spear slamming down with a blue shock wave','a blue dragon swallowing a spear tip'],
  ['a dragon emblem coiled around a vertical spear','a charging spearhead breaking a wall of shields','a blue dragon made of wind running along the ground','a giant blue dragon bursting through the clouds, spear in its mouth'],
  'The hero charges forward at full speed, spear levelled. A huge blue dragon of light wraps around the spear and roars ahead'),
 ('Thần Thương','gold','one perfect thrust that ends the fight',
  ['a single thin golden thrust through a ring target','many golden spears merging into one','a golden spear returning to an open hand','a golden spear falling like a thunderbolt','one needle of golden light piercing a black sun'],
  ['an emblem: one golden spear tip in front of a full moon','an eye reflected on a polished spearhead','a spear frozen in the air with circles of pressure around it','one colossal golden spear of light splitting the sky in two'],
  'The hero stands completely still, spear raised for one decisive thrust. One colossal golden spear of light hangs in the sky directly behind')),
('cung','Cung','long bow','leaf green',
 ['an arrow shaped like a running white wolf','five arrows flying close together in one line','three arrows with bamboo stalks growing up around them','a white deer made of light leaping out of an arrow','a whole forest bent into one gigantic bow'],
 ['an arrow flying in a spiral with dandelion seeds','five archer shadows made of willow leaves shooting together','an arrow curving around a tree trunk','an archer swinging on a vine and shooting from the air','thousands of arrows flying upward through the clouds like seeds in the wind'],
 ('Thần Xạ','gold','one arrow decides everything',
  ['a golden wolf head arrow','five arrows merging into one golden arrow','a golden arrow splitting a bamboo stalk','a golden deer with glowing antlers shaped like a bow','one huge golden arrow on a drawn bow'],
  ['a hawk eye emblem with an arrow as its pupil','an arrow passing through three rings in a row','a bow drawn so far that the string glows white','one blazing golden arrow crossing the whole sky like a comet'],
  'The hero draws the bow to its full length, one eye glowing gold. One enormous arrow of golden light is ready on the string'),
 ('Độc Tiễn','toxic green','poison that finishes the work alone',
  ['a green arrow dripping poison','five arrows with small poison clouds','thorny vines growing out of an arrow','a ghostly green deer made of mist','a rain of green arrows over a swamp'],
  ['a snake emblem coiled around an arrow','a glass vial tied to an arrow breaking open','a poisonous flower growing from a wound-shaped crack in stone','a giant green serpent of mist rising out of a hundred arrows'],
  'The hero crouches low with a poison-tipped arrow on the string. Green mist drifts around and forms the shape of a giant serpent behind')),
('con','Côn','wooden staff','jade green',
 ['a staff sweeping low in a circle with roots spreading on the ground','a staff spinning into a round wind shield','a staff striking upward with tree roots bursting out of the ground','a staff planted in the ground with a fighter vaulting over it','a staff planted in the earth with a whole forest growing around it'],
 ['a bamboo staff sweeping the legs from below','a bamboo staff tip touching several glowing pressure points','a bamboo staff rising straight up with leaves spiralling around it','a green dragon made of bamboo leaves leaping forward','a blooming tree growing from a bamboo staff with soft healing light'],
 ('Cuồng Côn','red orange','hitting without rest until the enemy breaks',
  ['a staff sweep with a red orange shock wave','many red staff strikes overlapping','a burning staff breaking the ground upward','a staff smashing down with flying stones','a tree of red leaves exploding outward'],
  ['a roaring tiger emblem over a crossed staff','a staff blurring into six red arcs','a fist and a staff breaking a stone pillar','a giant red orange staff crushing a mountain top'],
  'The hero swings the staff down with full force, mouth open in a battle cry. Red orange shock waves and broken stones fly up all around'),
 ('Phi Côn','jade green','the staff leaves the hand and flies',
  ['a staff flying low in a circle by itself','a spinning staff thrown like a disc','a staff flying straight up with a green wind trail','a fighter standing on a flying staff','many flying staffs planted in a ring like a forest'],
  ['an emblem: a staff and two wings of leaves','a staff bouncing between three targets','a staff spinning above an open palm','a giant circle of flying jade staffs turning like a wheel'],
  'The hero leaps lightly in the air with open hands, not touching any weapon. The staff spins by itself around the hero inside rings of jade green wind')),
('truong','Trượng','magic water staff','water blue',
 ['three water arrows flying in a row','ice spikes stabbing up from the ground','a round bubble prison lifted into the air','a curved curtain of water protecting a figure','three water dragons rising from the sea'],
 ['a crescent moon blade made of water','sharp ice crystals under a crescent moon','a bubble prison with the moon reflected on it','a round mirror of still water','a whole sea rising as one tall wave under a full moon'],
 ('Băng Sư','pale ice white','freezing the enemy in place',
  ['an arrow of clear ice','a ring of tall ice spikes','a figure frozen inside an ice block','a wall of ice shaped like a mirror','an ice dragon breathing frost'],
  ['a snowflake emblem with a staff in the middle','frozen chains wrapped around a sword','a frozen flower cracking','a palace of ice growing out of the ground, all spikes pointing to the sky'],
  'The hero plants the staff on the ground and stands like a statue. Huge pale ice spikes rise in a ring behind and the air is full of frost'),
 ('Hải Vương','deep sea blue','letting the whole sea loose',
  ['a water arrow turning into a wave','a water spout breaking the ground','a whirlpool seen from above','a curling wave used as a shield','a giant sea dragon with glowing eyes'],
  ['a trident-shaped wave emblem','a whale made of water jumping over a wave','a vortex pulling in broken ships','one colossal wave covering the moon'],
  'The hero opens both arms, staff in one hand. A colossal dark blue wave curls high behind and a sea dragon looks out from it')),
('quat','Quạt','folding fan','sky blue and white',
 ['the sharp edge of a fan cutting a falling leaf','a spinning fan surrounded by flying petals','one sweep of a fan raising a water wave','a figure riding a small whirlwind on an open fan','a tall tornado of ice crystals'],
 ['a fan edge leaving one thin curved cut of light','flower petals turning in a circle around an open fan','a fan pushing a wave back to where it came from','a round white fan floating on rising wind','a quiet spiral of ice water held between two hands'],
 ('Vũ Phiến','pink','dancing in the middle of the enemies',
  ['a pink fan cutting through petals','a circle of pink fans like a flower','a pink ribbon of wind','a dancer spinning on a whirlwind','a storm of pink petals and fan blades'],
  ['a peony emblem made of open fans','two fans crossing like butterfly wings','footprints of light in a circular dance pattern','a giant flower of one hundred spinning fans'],
  'The hero spins gracefully in a dance pose, fan open. Many glowing pink fans and petals circle around like a giant flower'),
 ('Phong Sư','teal','commanding the wind from far away',
  ['a thin teal wind blade from a fan','leaves carried by a straight line of wind','a wall of teal wind','a bird made of wind','a teal tornado touching the clouds'],
  ['a cloud and wind spiral emblem','an arrow of compressed air','an eye in the centre of a storm','three giant teal tornadoes merging into one'],
  'The hero stands calm with the fan lowered, sleeves blown sideways. A gigantic teal tornado rises far behind and obeys the hero')),
('dao','Đao','heavy long-handled blade','fire red and orange',
 ['a horizontal slash of dark red fire','a blade breaking through a piece of armour','a fire dragon rising from an upward slash','a blade falling from the sky like a meteor','a pillar of white-hot true fire around a blade'],
 ['a curved ribbon of red fire from a blade','two burning cuts crossing in an X','a blade sweeping up a spiral of flames','a phoenix diving down with a blade','a lotus of three coloured flames around a blade'],
 ('Cuồng Đao','blood red','the more it hurts the stronger it gets',
  ['a jagged blood red slash','a cracked armour plate with red light inside','a red wolf made of rage and fire','a blade smashing the ground with red cracks','a red storm of wild slashes'],
  ['a snarling beast mask emblem over a blade','a chain breaking apart','a beating heart of red fire with a blade through a ring around it','one enormous blood red slash tearing the ground open'],
  'The hero lunges low to the right and has just finished a wild one-handed chop, eyes glowing, teeth clenched. One huge jagged blood red crescent shows the path of the blade, with red shards flying and the ground cracking under the front foot'),
 ('Hỏa Đao','orange gold','mastering the fire, one cut and let it burn',
  ['a blade wrapped in calm orange fire','a burning mark left on armour','an orange fire dragon coiled around a blade','a rain of small fire stars','a golden flame in the shape of a lotus'],
  ['a flame emblem shaped like a blade','a line of fire running along the ground','a hand closing to put out a flame','a giant fire dragon circling a blade pointing to the sky'],
  'The hero stands tall, calm and in control like a general, one hand holding the heavy blade upright beside the body, a small flame floating above the other open palm. Orange gold fire rises behind and forms a huge dragon')),
('tieu','Phi tiêu','four-blade throwing star','ember orange',
 ['a burning throwing star flying out and coming back','a fire star bouncing between three targets','a star stuck in the ground spinning a ring of fire','a ninja dashing to catch a flying fire star','thousands of fire stars falling like a burning rain'],
 ['a golden crescent star with a looping fire trail','a star ricocheting in a zigzag of sparks','a ring of fire seen from above with a star in the centre','a star returning from behind a target','a gigantic turning ring of fire made of crescent stars'],
 ('Ám Ảnh','dark violet','hiding in the shadow and striking once',
  ['a black star with a violet edge','a shadow hand throwing a star','a puddle of shadow with two eyes','a figure half dissolved into smoke','a night sky full of violet stars'],
  ['a masked face emblem half in shadow','a throwing star coming out of a shadow on the ground','a cloak with nobody inside','a giant shadow figure closing its hand over the moon'],
  'The hero crouches, body half dissolved into dark violet smoke, eyes glowing. A giant shadow version of the hero rises behind'),
 ('Hồi Tiêu','orange','every star thrown comes back',
  ['a star with a perfect circular fire trail','two stars crossing paths','a wheel of fire stars on the ground','a hand catching a burning star','a spiral galaxy of fire stars'],
  ['an emblem: four blades forming an endless loop','a star splitting into two on the way back','a shield made of circling stars','a huge burning wheel of returning stars, all pointing to the centre'],
  'The hero stands in the open with both arms spread wide. Three bright rings of burning orange throwing stars orbit around the body')),
('riu','Rìu','giant battle axe','earth brown and amber',
 ['an axe splitting the ground into a line of stone spikes','a spinning axe flying in a circle back to the hand','a stomping foot with stone pillars rising around it','a very wide horizontal axe swing with a heavy wind','an axe cleaving a mountain in two'],
 ['an axe chopping down like a bull charge with dust and stone','a round axe spinning through the air with golden dust','stone terraces rising like steps around a foot','a wide axe sweep cutting a row of rocks','an axe breaking a huge boulder into amber light'],
 ('Bá Phủ','gold','everything in one single cut',
  ['a golden axe edge shining','a golden axe flying straight','a golden crack in a stone shield','a golden half moon swing','a golden line splitting a black rock'],
  ['a bull head emblem with an axe between the horns','an axe raised in front of the sun','a stone gate cut cleanly in half','one gigantic golden axe blade falling from the sky'],
  'The hero lifts the giant axe high with both hands, perfectly still before the strike. A gigantic golden ghost axe hangs in the sky behind'),
 ('Địa Chấn','earth brown and amber','making the whole ground fight',
  ['a crack in the ground with amber light','an axe stuck in the earth with ripples','a circle of sharp stones','a rolling wave of earth and rocks','a stone fist rising out of the ground'],
  ['a mountain emblem with an amber crack','a stone giant arm holding an axe','floating rocks around a footprint','a stone titan standing up out of a broken plain'],
  'The hero drives the axe deep into the ground. The earth breaks open with amber light, rocks float up and a stone titan rises behind')),
('dan','Đàn','long zither (guzheng)','amber and bronze',
 ['one sound wave shaped like a blade crossing a zither string','many fast golden notes flying from vibrating strings','a line of stone spikes growing from a zither sound wave','mountains shaking with rings of sound','a giant zither made of light in the sky'],
 ['a sound blade with golden butterflies','sound waves opening like a blooming flower on strings','amber stone crystals humming with rings of sound','a swarm of golden butterflies moving like a river over mountains','a great butterfly of light with zither strings on its wings'],
 ('Âm Sát','silver blue','the sound becomes a real blade',
  ['a silver string cutting through the air','five thin sound blades','a crystal breaking from a single note','a silver shock wave over mountains','a zither with strings made of swords'],
  ['an emblem: a zither string drawn like a bow','a glass bell shattering','one straight silver line cutting a falling leaf','a sky filled with silver sound blades all falling from one zither'],
  'The hero plucks one string of the floating zither with force. The string turns into long silver blue blades of sound that fly out in a fan'),
 ('Ma Cầm','dark violet','music that bends the mind',
  ['a violet note with an eye inside','dark strings wrapped around a heart','a cracked mask with violet light','a violet butterfly with skull-like wing marks','a zither with ghost hands playing it'],
  ['an emblem: a zither and a closed eye','dropped weapons on the ground under violet notes','a mind shown as a maze with a single thread','a huge calm violet spirit playing a zither in the night sky'],
  'The hero plays the zither with closed eyes, calm and distant. Pale violet spirits rise from the strings and swirl into a huge ghostly face behind')),
]

# ---------- huong cua tranh class. Anh nhan vat nghieng quay TRAI, anh mau lao sang PHAI:
# khong ghi ro huong thi ChatGPT tron ca hai (mat mot huong, chan mot huong).
PHAI = '''Direction, very important: the whole body moves to the RIGHT side of the picture. Face, chest, hips, knees and both feet all point right. The front foot is on the right, the back foot is on the left. Hair, ribbons, cloth and dust all stream to the left.'''
TRUOC = '''Direction, very important: the hero faces the viewer. Face, chest, hips and feet all point to the front. Hair, ribbons and cloth all blow to the same side.'''
CHUNG = '''In image 2 the side view faces left and the weapon is only carried on the back: use image 2 for the design only, not for direction, pose or weapon position. The hands and the weapon must make one believable movement.'''
# Dao: moi nguoi mot dang rieng, khong ep theo anh mau
DANG = {
 ('dao','trai','nam'): 'He dives down from the air like a hunting beast, body twisted, coat and hair flying up, a wild grin and glowing eyes. One hand swings the heavy blade down in front of him towards the enemy below, the other hand is open like a claw. A huge jagged blood red slash trail follows the swing from above, red shards and broken stones fly around.',
 ('dao','trai','nu'): 'She spins low to the ground in a fierce one-handed sweep, one knee bent, the other leg stretched out, long hair and cloth whirling around her, eyes glowing and fixed on the enemy. The heavy blade is at the end of her stretched arm. A huge jagged blood red ring of slashes follows the spin around her, with red shards and dust.',
 ('dao','phai','nam'): 'He stands relaxed and fearless, weight on one leg, the heavy blade resting across one shoulder and held by one hand, the other hand hanging loose with small flames running over the fingers. He looks down at the enemy with a calm half smile. Orange gold fire rises behind him and forms a huge dragon with its head above his shoulder.',
 ('dao','phai','nu'): 'She walks slowly towards the viewer like a queen of fire, chin up, calm eyes, long hair and cloth lifted by the heat. One hand drags the heavy blade behind her, its tip cutting a burning line in the ground, the other hand is raised beside her with a small flame turning above the palm. The burning line rises behind her and forms a huge orange gold fire dragon.',
}
DANG_CAU = '''Pose: this is only the idea. Be creative with the body language, the camera angle and the flow of the cloth, and make it dramatic with a strong clear silhouette. Do not copy the pose of image 1 or image 2.
Only two rules for the weapon:
- One hand holds it. The other hand does not touch it.
- The smooth curved side of the blade is the sharp side: it faces away from the hero, towards the enemy or the direction of the swing. The side with the notches is the dull back. Any magic trail comes after the dull back, never in front of the sharp side.
The body must make sense: head, chest, hips and legs belong to one natural movement.'''
HUONG = {
 ('kiem','trai'): (PHAI, 'The sword handle is at the hip, the blade points back to the left. The after-images are on the left, behind her.'),
 ('kiem','phai'): (TRUOC, 'The sword is held low in the other hand.'),
 ('thuong','trai'): (PHAI, 'The spear is level, its tip points right, far in front of the body. The dragon head is at the right and its tail is at the left.'),
 ('thuong','phai'): (PHAI, 'The spear is drawn back at shoulder height, level, its tip points right. The giant spear of light points the same way.'),
 ('cung','trai'): (PHAI, 'The bow is held out on the right, the string is pulled back to the left, the arrow points right.'),
 ('cung','phai'): (PHAI, 'The bow is held out on the right, the string is pulled back to the left, the arrow points right. The serpent behind also looks right.'),
 ('con','trai'): (PHAI, 'Both hands hold the staff. It comes down in an arc from the upper left and hits the ground on the right, in front of the hero. The stones fly up from that point.'),
 ('con','phai'): (PHAI, 'The staff is in the air on the right, in front of the open hands.'),
 ('truong','trai'): (TRUOC, 'The staff stands upright on the ground beside the hero, held in one hand, its head at the top.'),
 ('truong','phai'): (TRUOC, 'The staff is upright in one hand, its head at the top. The wave and the dragon rise behind the hero, centred.'),
 ('quat','trai'): (PHAI, 'One arm reaches right with the open fan, the other arm trails to the left. The petals turn around the body in one direction.'),
 ('quat','phai'): (TRUOC, 'The fan is in one lowered hand. The tornado is behind the hero, centred.'),
 ('tieu','trai'): (PHAI, 'One hand on the right is low and ready, the other hand holds the throwing star back on the left. The smoke trails to the left. The giant shadow has the same pose and looks right.'),
 ('tieu','phai'): (TRUOC, 'All the stars turn around the body in the same direction.'),
 ('riu','trai'): (TRUOC, 'The axe is straight above the head, held by the handle with both hands, the blade at the top. The ghost axe has the same angle.'),
 ('riu','phai'): (PHAI, 'Both hands hold the handle. The sharp edge of the axe is buried in the ground on the right, in front of the hero, the back of the axe head is up, and the handle leans back to the left. The cracks spread from the axe head.'),
 ('dan','trai'): (PHAI, 'The zither floats level at waist height, in front of the hero on the right, strings up, both hands on the strings. The blades of sound fly to the right.'),
 ('dan','phai'): (TRUOC, 'The zither floats level at waist height in front of the hero, strings up, both hands on the strings. The ghostly face is behind the hero, centred.'),
}
# ---------- dung prompt: moi prompt tu du, khong can tin nhan mo dau
LUU = 'gen_ai/dau_vao/ui/cay_ky_nang/'
ds = lambda a: '\n'.join(f'{i+1}. {x}' for i, x in enumerate(a))
DAU = 'Use only the images attached to this message. Ignore any earlier images in this chat. Draw it now, do not ask questions.\n\n'
KIEU = '''Style: real pixel art for an HD-2D wuxia RPG, big crisp pixels, few colours. Night mood: deep indigo and black, antique gold, one strong magic colour. No blur, no smooth painting, no glossy mobile-game look.'''
LUOI = KIEU + '''
Sheet rules: same pixel size, outline and shading as image 1. The same flat dark indigo background in every cell. One clear subject per cell, readable at 40x40 pixels, every silhouette different. All cells are equal squares in a perfect grid with equal dark gaps. No frames, no borders, no text, no letters, no numbers.'''
I4, I10 = '04_bieu_tuong_chieu.png', '10_chieu_chinh_kiem.png'
BAI = []          # (nhom, tieu de, [anh], ten luu, prompt)
for ma, ten, vk, mau, nam, nu, L, Rr in P:
    if nam:
        BAI.append((ten, 'A. 5 chiêu chính, nam và nữ', [I4, I10], f'A_{ma}.png', DAU + f'''Draw one sheet of 10 square skill icons for a wuxia fighter with a {vk}. Landscape image, 5 columns and 2 rows.
Image 1 is the style to copy. Image 2 only shows how a male row and a female row can differ: do not copy its swords.
Main colour: {mau}, with white highlights.

Top row, male fighter, heavy and sharp shapes:
{ds(nam)}

Bottom row, female fighter, lighter and more flowing shapes:
{ds(nu)}

Icon 5 of each row is the ultimate skill: the largest and brightest.

{LUOI}'''))
        BAI.append((ten, f'B. 10 biến chiêu: {L[0]} và {Rr[0]}', [I4], f'B_{ma}.png', DAU + f'''Draw one sheet of 10 square skill icons for a wuxia fighter with a {vk}. Landscape image, 5 columns and 2 rows.
Image 1 is the style to copy, not the content: do not copy its swords.

Top row, main colour {L[1]}, idea "{L[2]}":
{ds(L[3])}

Bottom row, main colour {Rr[1]}, idea "{Rr[2]}":
{ds(Rr[3])}

{LUOI}'''))
    BAI.append((ten, f'C. 8 hình cây nâng cao: {L[0]} và {Rr[0]}', [I4], f'C_{ma}.png', DAU + f'''Draw one sheet of 8 square skill icons for two advanced classes of a wuxia fighter with a {vk}. Landscape image, 4 columns and 2 rows.
Image 1 is the style to copy, not the content: do not repeat its pictures.

Top row, main colour {L[1]}, idea "{L[2]}":
{ds(L[4])}

Bottom row, main colour {Rr[1]}, idea "{Rr[2]}":
{ds(Rr[4])}

In each row, icon 1 is the class emblem, symmetric like a seal. Icon 4 is the ultimate skill: it fills the whole cell and is the most impressive.

{LUOI}'''))
    for H, kh, mau_tranh in ((L, 'trai', '07_tranh_class_anh_kiem.png'), (Rr, 'phai', '08_tranh_class_kiem_tien.png')):
        for g, gt in (('nam', 'nam'), ('nu', 'nữ')):
            if ma == 'kiem' and g == 'nam':
                continue
            the = H[5] if ma == 'kiem' else H[5].replace('The hero', 'He' if g == 'nam' else 'She', 1)
            dang = f'{DANG[ma, kh, g]}\n\n{DANG_CAU}' if (ma, kh, g) in DANG else f'{the}.\n{HUONG[ma, kh][0]}\n{HUONG[ma, kh][1]}\n{CHUNG}'
            BAI.append((ten, f'D. Tranh class {H[0]}, {gt}', [mau_tranh, f'nhan_vat/{ma}_{g}.png'], f'D_{ma}_{kh}_{g}.png', DAU + f'''Draw one square illustration of a {'male' if g == 'nam' else 'female'} wuxia hero.
Image 1 is the style, pixel size and lighting to copy, not the character and not the pose.
Image 2 is the hero, front view and side view: keep the same face, hair, headwear, outfit, colours and weapon ({vk}). Use taller, more heroic proportions like image 1.

{dang}
Main magic colour: {H[1]}.

{KIEU}
Deep indigo background that fades to pure black at all four edges. Full body, centred, nothing important near the edges. One hero only, no other real people, no text, no frame.'''))
for m, t, d in (('moc', 'Mộc', 'a bamboo and old forest silhouette with drifting mist and a few tiny green fireflies'),
                ('thuy', 'Thủy', 'a still night sea with faint waves, distant cliffs and a pale blue moon reflection'),
                ('hoa', 'Hỏa', 'dark volcanic ridges with a few thin glowing red cracks and rare embers'),
                ('tho', 'Thổ', 'flat-topped rocky canyons, sand haze and the silhouette of an old fortress wall')):
    BAI.append(('Nền', f'E. Nền {t} (không bắt buộc)', ['09_nen_dem.png', '01_man_cay_goc.png'], f'E_nen_{m}.png', DAU + f'''Draw one wide 16:9 night background for the skill tree screen of my game.
Image 1 is the style, darkness and calm to copy. Image 2 only shows where the UI will sit on top: do not draw any UI.

Landscape: {d}. Put it only in the bottom quarter and keep it very dark.
The rest is an almost empty deep indigo sky with very few stars, and one small thin crescent moon a little to the right of the centre, near the top. Low contrast, quiet, elegant.

{KIEU}
No characters, no UI, no frames, no text.'''))
SUA = [('Tranh bị ngược hướng (mặt một bên, chân một bên)', 'The directions are mixed. Redraw the hero so that face, chest, hips, knees and both feet all point to the RIGHT, with the front foot on the right. The weapon swings from the left side to the right side. Hair, cloth and magic trails all stream to the left. Keep the same character, style and colours.'),
       ('Ô lệch, to nhỏ không đều', 'Keep the same icons, but redraw the sheet as a perfect grid: every cell is the same square size with equal dark gaps.'),
       ('Lưỡi vũ khí bị lật (sống dao đi trước)', 'Only fix the weapon: the blade is flipped. Mirror the blade across its handle, so that the sharp curved cutting edge is on the side that moves forward in the swing, and the dull back is on the side of the magic trail. Keep the pose, the hands, the character, the trail and everything else exactly the same.'),
       ('Có chữ hoặc số', 'Remove all text, letters and numbers. Keep everything else the same.'),
       ('Quá mượt, không ra pixel', 'Too smooth. Redraw with bigger, crisper pixels and fewer colours, like the style image I uploaded.'),
       ('Nhân vật khác bản gốc', 'The hero must match the character image: same hair, headwear, outfit, colours and weapon. Only the pose and the magic are new.'),
       ('Hình rối', 'Too busy. Keep one main subject, remove small details, make the background darker and emptier.'),
       ('Viền tranh không tan vào đen', 'Fade all four edges to pure black. No visible border.')]

# ---------- trang html
G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = G + '/gen_ai/chatgpt_cay_ky_nang/'
e = html.escape
TEN = {'04': 'Mẫu biểu tượng', '10': 'Mẫu hàng nam, nữ', '07': 'Mẫu tranh', '08': 'Mẫu tranh', '09': 'Mẫu nền', '01': 'Màn cây kỹ năng', 'nh': 'Nhân vật'}
nhom = list(dict.fromkeys(b[0] for b in BAI))
dung = sorted({a for b in BAI for a in b[2]})
for a in dung:
    assert os.path.exists(R + 'ref/' + a), a
the = []
for n in nhom:
    the.append(f'<section data-n="{e(n)}">')
    for i, (k, td, anh, luu, pr) in enumerate(BAI):
        if k != n:
            continue
        hinh = ''.join(f'<figure><a href="ref/{a}" target="_blank" title="Bấm để mở ảnh to"><img src="ref/{a}" alt="{e(TEN[a[:2]])}" loading="lazy"></a>'
                       f'<figcaption><b>{j+1}</b> {TEN[a[:2]]}</figcaption><button class="anh" data-a="{a}">Chép ảnh {j+1}</button></figure>' for j, a in enumerate(anh))
        the.append(f'<article id="b{i}"><header><h2>{e(td)}</h2><label><input type="checkbox" data-x="{luu}"> Đã xong</label></header>'
                   f'<div class="than"><div class="refs">{hinh}</div><div class="pr"><button class="chep">Chép prompt</button><pre>{e(pr)}</pre>'
                   f'<p>Lưu tên: <code>{luu}</code> <button class="ten" data-t="{luu}">Chép tên</button></p></div></div></article>')
    the.append('</section>')
sua = ''.join(f'<li><span>{a}</span><button class="nhanh" data-t="{e(b)}">Chép câu sửa</button></li>' for a, b in SUA)
DL = json.dumps({a: base64.b64encode(open(R + 'ref/' + a, 'rb').read()).decode() for a in dung})
TRANG = '''<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Prompt ChatGPT: cây kỹ năng</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#12111d;color:#e6e2f2;font:16px/1.5 system-ui,"Segoe UI",sans-serif}
.tren{position:sticky;top:0;z-index:2;background:#12111df5;border-bottom:1px solid #35324f;padding:12px 20px}
.tren h1{font-size:18px;margin:0 0 8px}nav{display:flex;flex-wrap:wrap;gap:6px}
button{font:inherit;font-size:14px;color:#e6e2f2;background:#26243c;border:1px solid #4a4668;border-radius:6px;padding:6px 12px;cursor:pointer}
button:hover{background:#34314f}button:focus-visible,a:focus-visible{outline:2px solid #f3c45c;outline-offset:2px}
nav button[aria-pressed=true]{background:#f3c45c;color:#1a1626;border-color:#f3c45c}
main{max-width:1180px;margin:0 auto;padding:20px}section{display:none}section.hien{display:block}
article{background:#1b1a2b;border:1px solid #35324f;border-radius:8px;padding:16px;margin-bottom:20px}article.xong{opacity:.5}
header{display:flex;justify-content:space-between;align-items:center;gap:16px;margin-bottom:12px}h2{font-size:18px;margin:0}label{white-space:nowrap;cursor:pointer}
.than{display:grid;grid-template-columns:300px minmax(0,1fr);gap:20px}figure{margin:0 0 16px}figure img{display:block;width:100%;max-height:190px;object-fit:contain;background:#0a0a12;border:1px solid #35324f;border-radius:6px}
figcaption{font-size:14px;color:#aaa5c6;margin:6px 0}figure button{width:100%}
.chep{background:#f3c45c;color:#1a1626;border-color:#f3c45c;font-weight:600;font-size:16px;padding:10px 24px}.chep:hover{background:#ffd98a}
pre{white-space:pre-wrap;background:#12111d;border-radius:6px;padding:12px;max-height:340px;overflow:auto;font:13px/1.5 Consolas,monospace;margin:12px 0}p{margin:0}
details{margin-top:8px}ul{list-style:none;margin:8px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:6px 20px}li{display:flex;gap:8px;align-items:center;font-size:14px}summary{cursor:pointer;font-size:14px}
@media(max-width:760px){.than{grid-template-columns:1fr}}
</style>
<div class="tren"><h1>Prompt ChatGPT cho cây kỹ năng <small id="dem"></small></h1><nav>__NAV__</nav><details><summary>Ảnh ra chưa ổn? Câu sửa nhanh</summary><ul>__SUA__</ul></details></div>
<main>__THE__</main>
<script>
const ANH=__DL__;
const $=(s,g=document)=>[...g.querySelectorAll(s)];
const bao=(b,t)=>{b.dataset.goc??=b.textContent;b.textContent=t;clearTimeout(b.h);b.h=setTimeout(()=>b.textContent=b.dataset.goc,1600)};
async function chepChu(b,t){try{await navigator.clipboard.writeText(t);bao(b,'Đã chép')}catch{const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();const ok=document.execCommand('copy');a.remove();bao(b,ok?'Đã chép':'Không chép được, hãy bôi đen')}}
async function chepAnh(b){try{const d=Uint8Array.from(atob(ANH[b.dataset.a]),c=>c.charCodeAt(0));await navigator.clipboard.write([new ClipboardItem({'image/png':new Blob([d],{type:'image/png'})})]);bao(b,'Đã chép ảnh')}catch{bao(b,'Không chép được, bấm vào ảnh')}}
document.onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.className=='chep')chepChu(b,b.nextElementSibling.textContent);else if(b.className=='anh')chepAnh(b);else if(b.dataset.t)chepChu(b,b.dataset.t);else if(b.dataset.m)mo(b.dataset.m)};
const nho={doc(k){try{return localStorage.getItem(k)}catch{return null}},ghi(k,v){try{localStorage.setItem(k,v)}catch{}}};
function mo(n){$('section').forEach(s=>s.classList.toggle('hien',s.dataset.n==n));$('nav button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m==n));nho.ghi('ckn_nhom',n);scrollTo(0,0)}
function dem(){const o=$('input[data-x]');document.getElementById('dem').textContent='· xong '+o.filter(i=>i.checked).length+' / '+o.length;o.forEach(i=>i.closest('article').classList.toggle('xong',i.checked))}
$('input[data-x]').forEach(i=>{i.checked=nho.doc('ckn_'+i.dataset.x)=='1';i.onchange=()=>{nho.ghi('ckn_'+i.dataset.x,i.checked?'1':'0');dem()}});
dem();const cu=nho.doc('ckn_nhom');mo($('section').some(s=>s.dataset.n==cu)?cu:'__DAU__');
</script></html>'''
nav = ''.join(f'<button data-m="{e(n)}">{e(n)}</button>' for n in nhom)
t = TRANG.replace('__NAV__', nav).replace('__SUA__', sua).replace('__THE__', '\n'.join(the)).replace('__DL__', DL).replace('__DAU__', nhom[0])
open(R + 'PROMPT_CHATGPT.html', 'w', encoding='utf8', newline='\n').write(t)
print(len(BAI), 'prompt', round(len(t) / 1e6, 1), 'MB')
