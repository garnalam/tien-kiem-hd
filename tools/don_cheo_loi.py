"""Lời dẫn vẽ đòn thường hướng chéo cho từng nhân vật (tools/don_cheo.py). {toi} = toward the lower left / upper left.
CU: (đại từ, khung ảnh, câu tả vũ khí + vệt). Vệt chỉ có ở người mà đòn hướng thẳng cũng có vệt vẽ liền."""
KHONG = 'Crisp solid weapon in every frame: no trail, no arc, no blur, no glow, no sparks. The floor stays empty and clean.'
LUA = 'During the fast swing one thin clean arc of orange-red fire follows the blade and fades within three frames; the floor stays empty and clean.'
NUOC = 'During the fast swing one thin clean arc of light blue water follows it and fades within three frames; the floor stays empty and clean.'
CU = {
 'kim_giao_nu': ('She', 160, 'The long slender all-silver spear with a white tassel is one rigid thin straight line, same length in every frame, gripped in both hands. The tall white plume and gold crown stay on her head. ' + KHONG),
 'kim_kiem': ('She', 160, 'The slender straight silver sword with a small gold crossguard is rigid, same length in every frame, always in her hand. The gold crown stays on her head. ' + KHONG),
 'kim_kiem_nam': ('He', 192, 'The huge broad greatsword with gold-trimmed blade is rigid, same big size in every frame, gripped in both hands. The white ponytail plume and gold crown stay on his head. ' + KHONG),
 'moc_gay': ('She', 160, 'The green bamboo staff with jade rings is one rigid straight rod, same length in every frame, gripped in both hands. ' + KHONG),
 'moc_gay_nam': ('He', 160, 'The gnarled wooden staff with a spiral curled top wrapped in vines is rigid, same length in every frame, gripped in both hands. ' + KHONG),
 'tho_riu': ('He', 192, 'The great double-bladed battle axe is rigid, two big grey blades, same big size in every frame, gripped in both hands. ' + KHONG),
 'tho_riu_nu': ('She', 200, 'The big battle axe with a wide curved steel blade on a gold head is rigid, same big size in every frame, gripped in both hands. ' + KHONG),
 'hoa_dai_dao': ('He', 216, 'The huge guandao with a big curved steel blade and red tassel is rigid, same length in every frame, gripped in both hands. ' + LUA),
 'hoa_dai_dao_nu': ('She', 216, 'The guandao with a serrated red blade on a long dark pole is rigid, same length in every frame. ' + LUA),
 'thuy_quat': ('She', 200, 'The large round cream silk fan painted with blue waves is a flat rigid disc on a short handle, same big size in every frame, she never lets go of it. ' + NUOC),
 'thuy_quat_nam': ('He', 200, 'The open folding war fan with pale blue wave pattern keeps the same big size and shape in every frame. ' + NUOC),
 'thuy_truong': ('He', 176, 'The silver staff with a big silver dragon head holding a pearl is rigid and straight, same length in every frame. ' + KHONG),
 'thuy_truong_nu': ('She', 208, 'The slender silver staff topped by a big silver crescent moon with a blue water drop is rigid and straight, same length in every frame. ' + NUOC),
 'tho_dan_nam': ('He', 176, 'The dark wooden zither is a rigid long flat board, same size and shape in every frame, never dropped. No trail, no glow, no music notes. The floor stays empty and clean.'),
 'tho_dan_nu': ('She', 160, 'The red wooden zither with golden flowers is a rigid long flat board, same size and shape in every frame, never dropped. No trail, no glow, no music notes. The floor stays empty and clean.'),
 'hoa_tieu4': ('She', 160, 'The throwing star is a rigid golden object with four curved crescent blades, same big size until released. No trail, no glow, no flash, no fire.'),
 'hoa_tieu4_nam': ('He', 176, 'The throwing star is a rigid black iron object with four pointed blades with red edges, same big size until released. No trail, no glow, no flash, no fire.'),
 'moc_cung': ('He', 160, 'The wooden recurve bow keeps the same size and shape in every frame and always stays in his left hand. No trail, no glow, no flash, no flying arrow after the release.'),
 'moc_cung_nu': ('She', 160, 'The vine-wrapped wooden bow keeps the same size and shape in every frame and always stays in her left hand. No trail, no glow, no flash, no flying arrow after the release.'),
}
VE = ', then returns to the ready stance.'
NEM = ' Right after the release both hands are EMPTY and the star is gone from the picture; the empty arm stays stretched {toi} in the follow-through, then relaxes.'
BAN = ' Then takes a new arrow from the quiver, nocks it and draws back to the same full-draw pose.'
MO = {
 'kim_giao_nu': {
  'j1': (12, 'Graceful fast spear thrust: pulls the spear back, then steps into a deep lunge and stabs the spear tip straight out {toi} at full arm length, holds the stab, draws back' + VE),
  'j2': (12, 'Wide spear sweep: winds the spear back to the right side of the picture at waist height, then swings it {toi} in one flat arc across the front so the tip ends far out on the left side' + VE),
  'j3': (16, 'Leaping spear slam: crouches, leaps up raising the spear high overhead with both hands, comes down and slams the spear tip onto the ground {toi} in a low crouch, holds the impact pose, rises' + VE)},
 'kim_kiem': {
  'j1': (12, 'Fast diagonal sword slash: raises the sword high above the rear shoulder, then steps forward and slashes it down {toi} so the blade ends stretched out low in front, holds, long hair flowing' + VE),
  'j2': (12, 'Rising slash: lowers the sword until the tip nearly touches the ground, knees bent, then cuts upward {toi} from the ground to high above the head, body stretching up with the sword held high' + VE),
  'j3': (16, 'Spinning finisher: spins one full turn on the spot with the sword stretched out, long hair swirling, and ends the spin in a low lunge with one strong horizontal cut {toi}, holds the pose' + VE)},
 'kim_kiem_nam': {
  'j1': (12, 'Heavy diagonal greatsword slash: swings the greatsword back over the rear shoulder, then steps forward and slashes it down {toi} so the big blade ends stretched out low in front, holds' + VE),
  'j2': (12, 'Rising greatsword cut: lowers the big blade behind the hip near the ground, knees bent, then cuts upward {toi} from the ground to high above the head, holds the sword high' + VE),
  'j3': (16, 'Spinning finisher: spins one full turn on the spot with the greatsword stretched out, then ends with one heavy downward chop {toi}, the big blade stopping low in front, holds the pose' + VE)},
 'moc_gay': {
  'j1': (12, 'Fast staff thrust: pulls the bamboo staff back to the hip, then lunges with the front knee bent and thrusts the end of the staff straight out {toi} at full arm length, long hair and robe flowing, holds' + VE),
  'j2': (12, 'Low sweeping strike: crouches and winds the staff to the right side, then sweeps it {toi} in one wide flat arc at knee height across the front to the left side' + VE),
  'j3': (16, 'Leaping staff slam: twirls the staff overhead with both hands, leaps up, comes down and slams the end of the staff onto the ground {toi} in a low crouch, holds the impact pose, rises' + VE)},
 'moc_gay_nam': {
  'j1': (12, 'Fast staff thrust: pulls the wooden staff back to the hip, then lunges with the front knee bent and thrusts the curled top of the staff straight out {toi} at full arm length, holds' + VE),
  'j2': (12, 'Low sweeping strike: crouches and winds the staff to the right side, then sweeps the curled top {toi} in one wide flat arc at knee height across the front to the left side' + VE),
  'j3': (16, 'Leaping staff slam: twirls the staff overhead with both hands, leaps up, comes down and slams the curled top of the staff onto the ground {toi} in a low crouch, holds the impact pose, rises' + VE)},
 'tho_riu': {
  'j1': (12, 'Heavy diagonal axe chop: lifts the great axe over the rear shoulder, then steps forward and chops it down {toi} so the blades end low in front, holds the wide stance' + VE),
  'j2': (12, 'Heavy axe sweep: winds the great axe back to the right side at waist height, then swings it {toi} in one wide flat arc across the front so the blades end far out on the left side, holds' + VE),
  'j3': (16, 'Mighty overhead chop: raises the great axe high above the head with both hands, steps forward and brings it straight down {toi}, crouching deep, the blades stopping just above the ground in front, holds the impact pose, rises' + VE)},
 'tho_riu_nu': {
  'j1': (12, 'Heavy diagonal axe chop: lifts the big axe high above her shoulder, then steps forward, twists the hips and swings the axe down {toi} so the blade cuts to low in front, braid swinging, holds' + VE),
  'j2': (12, 'Heavy axe sweep: pulls the big axe back to the right side at waist height, then swings it {toi} in one wide flat arc across the front so the blade ends far out on the left side, braid swinging, holds' + VE),
  'j3': (16, 'Mighty overhead chop: lifts the big axe high above her head with both hands, back arched, steps forward and chops it straight down {toi}, crouching deep, the blade stopping just above the ground in front, holds the impact pose, rises' + VE)},
 'hoa_dai_dao': {
  'j1': (16, 'Wide guandao sweep: drags the guandao low behind him to the right, then lunges and swings the blade {toi} in one wide horizontal arc, ending in a low lunge with the blade stretched far out in front, holds' + VE),
  'j2': (16, 'Spinning uppercut: whirls once around with the guandao low, then rips the blade upward {toi} from the ground to high above the head, stands tall with the blade raised high, red scarf flying, holds' + VE),
  'j3': (16, 'Leaping guandao slam: leaps high into the air with the guandao raised overhead, then crashes down and chops the blade onto the ground {toi} in a deep crouch, holds the impact pose, rises' + VE)},
 'hoa_dai_dao_nu': {
  'j1': (16, 'Twirl and slash: twirls the guandao in one circle beside her body, then steps forward and slashes the red blade diagonally down {toi}, ending in a low lunge with the blade stretched out in front, holds' + VE),
  'j2': (16, 'Low spinning sweep: crouches and spins one full turn with the guandao skimming just above the ground all around her, ending in a low lunge with the blade pointing {toi}, holds' + VE),
  'j3': (16, 'Aerial release: springs up into the air, swings the guandao in a big circle and whips the blade forward {toi}, hovering in the air with the guandao pointed out and one leg bent, holds the hover, then lands softly' + VE)},
 'thuy_quat': {
  'j1': (16, 'Rising fan dance: sinks low and draws the round fan back behind her, then sweeps it forward {toi} and up in one graceful arc, ending on tiptoe with the fan raised high and long sleeves flowing, holds' + VE),
  'j2': (16, 'Whirling fan sweep: spins one full turn on tiptoe with the round fan held out at waist height, skirt swirling, then drops into a low long lunge pushing the fan out {toi}, holds' + VE),
  'j3': (16, 'Leap and press: leaps up into the air with the round fan held high above her head, floats down, kneels low and presses the fan flat onto the ground {toi} at arm length, head bowed, holds the kneeling pose, rises' + VE)},
 'thuy_quat_nam': {
  'j1': (16, 'Low lunging fan slash: draws the open fan back to the right, then lunges very low and slashes the fan {toi} in one flat horizontal arc, arm fully stretched, free arm thrown back, holds the long low lunge' + VE),
  'j2': (16, 'Overhead fan chop: rises tall with the open fan lifted high above the head, then lunges and chops the fan down {toi} in one big vertical arc to low in front, long hair flying, holds' + VE),
  'j3': (16, 'Throws the open fan: twists far back with the fan in the right hand, lunges low and hurls the fan away {toi}; right after the release both hands are EMPTY and the fan is gone from the picture, the empty hand stays stretched out {toi} for many frames; at the very end the fan is back in his hand and he stands up.')},
 'thuy_truong': {
  'j1': (16, 'Staff spell thrust: pulls the staff back to the hip with both hands, then steps into a lunge and thrusts the dragon head straight out {toi} at chest height, both arms stretched, robe fluttering, holds the pointing pose' + VE),
  'j2': (16, 'Staff spell swing: draws the dragon head back over the shoulder, then steps forward and swings it {toi} in one low rising arc, ending with the dragon head pointed out in front at chest height, holds' + VE),
  'j3': (16, 'Staff pound: hops up lifting the whole staff high and upright with the dragon head on top, then drops into a low wide stance and pounds the bottom end of the upright staff onto the ground in front {toi}, dragon head still on top, holds the low stance, rises' + VE)},
 'thuy_truong_nu': {
  'j1': (16, 'Moon dance: raises the moon staff high above her head standing on one leg, then sweeps the crescent moon down {toi} in one big arc and sinks into a low kneeling pose with the moon stretched out low in front, holds' + VE),
  'j2': (16, 'Whirling moon: spins one full turn with the staff stretched out, long hair and dress swirling, then swings the crescent moon up {toi} to high above her head, leaning back with one leg lifted, holds' + VE),
  'j3': (16, 'Wave call: floats up into the air with the moon staff raised high, then descends, plants the staff upright on the ground beside her with the moon on top, kneels on one knee and stretches her free hand out {toi}, holds the kneeling pose, rises' + VE)},
 'tho_dan_nam': {
  'j1': (16, 'Zither chop: hugs the zither and twists back, then stamps into a wide low stance and chops the flat of one hand sharply across all the strings {toi}, arm fully stretched out {toi}, sleeve flying, holds' + VE),
  'j2': (16, 'Upright zither strike: stands the zither upright on the ground on the left side of the picture beside him, raises one hand high, then sweeps it hard down along the strings, leaning {toi} in a lunge, holds the zither upright, then lifts it' + VE),
  'j3': (16, 'Leaping zither slam: leaps high into the air hugging the zither flat, one hand raised, then lands in a wide low lunge and slams both hands onto the strings {toi}, holds the low pose, rises' + VE)},
 'tho_dan_nu': {
  'j1': (16, 'Flying apsara pose: swings the red zither up behind her shoulder and stands balanced on one leg, then flicks one open hand out {toi} as if releasing a flower, holds the one-legged pose with the zither behind her shoulder, then lowers the zither' + VE),
  'j2': (16, 'Spin and kneel: spins one full turn on one foot with the red zither gliding around her, then kneels low with the zither on her lap and flicks both open hands out {toi} over the strings, holds the kneeling pose, rises' + VE),
  'j3': (16, 'Flying release: floats up into the air and lies gliding horizontally with legs stretched back and hair streaming, the red zither under her hands, stretches one arm out {toi} as if releasing a butterfly, keeps gliding, then lands softly' + VE)},
 'hoa_tieu4': {
  'j1': (12, 'Strong throw: swings the big star back at shoulder height with a deep twist, then steps forward and whips the arm {toi}, releasing the star.' + NEM),
  'j2': (12, 'Overhead throw: lifts the big star high above the head with both hands, back arched, then steps forward and hurls it hard {toi}, bending into a deep follow-through.' + NEM),
  'j3': (16, 'Spinning throw: spins one full turn on one foot holding the big star out at arm length, hair and skirt swirling, then lunges low and slings the star {toi}.' + NEM)},
 'moc_cung': {
  'j1': (12, 'Archer at full draw aiming {toi}: releases the string, the arrow is gone, the string hand flicks back behind the ear and the bow recoils a little.' + BAN),
  'j2': (12, 'Archer at full draw aiming {toi}: releases the string, the arrow is gone, leans back with the recoil, cape swaying; quickly takes two new arrows, nocks both and draws back to the same full-draw pose.'),
  'j3': (16, 'Kneeling power shot aiming {toi}: drops onto one knee with the bow still drawn, pulls the string even further back, holds the aim, then releases; the arrow is gone, the string hand flies back and the body recoils; keeps kneeling with the empty bow, then stands up at full draw again.')},
}
MO['hoa_tieu4_nam'] = {k: (n, t.replace('hair and skirt', 'hair and sash')) for k, (n, t) in MO['hoa_tieu4'].items()}
MO['moc_cung_nu'] = {k: (n, t.replace('cape', 'hair')) for k, (n, t) in MO['moc_cung'].items()}
