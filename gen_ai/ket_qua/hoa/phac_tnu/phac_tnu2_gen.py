# Phac lai chieu 2 phi tieu nu Nhat Sa (user 22/12: muon y tuong khac Vai Trai Day). 3 huong: A Luot Con (luot cat), B La Ban Thuong Doan (bao truoc, khoa huong), C Kim Tien Vu (mua dong xu vang, tang suc).
import re, sys
S_=sys.argv[1]; b=open('gen_ai/ket_qua/hoa/phac_tnu/phac_tn_base.py',encoding='utf8').read(); exec(b)
R='gen_ai/ket_qua/hoa/phac_tnu/'
ref=ai.tai_len('gen_ai/don_moi/hoa_tieu4/khoa/tay_khong_south_104.png'); rong=ai.tai_len('gen_ai/ket_qua/hoa/rong_thuc/p_chom_1_0.png')
N=('This exact young woman (same face, warm brown eyes, no mask, long wavy dark auburn hair with a high bun, small golden crown hairpin, red headband with gold flame, red ribbon, cream fur collar, sleeveless dark bodice, gold belt, red skirt panels with gold flame hem, black and gold bracers, red gold boots), same chibi pixel art style, same body size about 64 pixels tall, full body from head to feet, {}. '
 'Unarmed desert dancer, bare empty hands, proud, graceful and powerful, hair and skirt flowing with the motion. Whole picture fits inside with empty margin. Transparent background, nothing else.')
def ng(t,d,seed=611): D[t]=dict(description=N.format(d),width=168,height=144,no_background=True,seed=seed,n=2,reference_images=[{'url':ref,'usage':'face, hair, crown, outfit, colours, size and pixel art style of the woman'}])
def hu(t,w,h,d,seed=611): T[t]=dict(description=d+Y,width=w,height=h,no_background=True,seed=seed,n=1,reference_images=[{'url':rong,'usage':'only the pixel art rendering style: dark outlines, glowing orange-red-gold fire shading; do not draw this dragon'}])
P='seen from the side facing right, '
# A Luot Con
ng('f_luot',P+'balancing low like a sand surfer, feet wide apart sideways, knees bent, body leaning into a turn, one arm stretched forward and one arm stretched back for balance, hair streaming back')
ng('f_lat',P+'in mid air doing a graceful backward somersault, body tucked, knees to chest, hair whirling')
ng('f_buong',P+'crouching low and sweeping one open hand down toward the ground in front, as if laying something flat on the sand, other arm up behind')
# B La Ban Thuong Doan
ng('g_ngam',P+'standing sideways with one arm stretched straight forward, palm open and fingers pointing at a far target, other hand raised beside her ear, one eye closed, calm focused smile')
ng('g_lui',P+'back handspring, upside down with both hands on the ground and legs arched over in the air, hair hanging down')
ng('g_vut',P+'powerful overhand throwing follow-through, body twisted forward, right arm fully extended down forward with open hand, back leg lifted, skirt flaring')
# C Kim Tien Vu
ng('h_lac',P+'sensual desert dance pose, hips tilted to one side, one arm raised straight above the head with the index finger pointing up, other arm curved in front at the waist, chin up, confident smile')
ng('h_ran','facing the viewer, desert dance, both arms raised above the head in a snake-like wave, hips swayed to the side, one knee bent, skirt swinging')
ng('h_xoe',P+'proud finishing dance pose, one leg stepped forward, both arms opened wide to the sides with open palms, back arched, chin up, skirt flared out')
hu('song_con',320,224,'A colossal breaking dune crest of burning golden desert sand seen from the side, rushing to the right like a towering curling wave, but clearly made of sand: grainy golden and dark orange sand body with dune ripples, the curling top edge glowing white gold and blazing with flames, thick plumes of fiery sand dust spraying off the crest, the base sweeping along the ground')
hu('toe_cat',256,144,'A long rooster tail spray of molten glowing sand thrown up behind a fast moving point on the ground, fanning up and to the left, white gold droplets and burning sand grains, orange flames and soft golden dust, thinning out into sparks')
hu('la_ban',256,256,'A majestic ancient golden armillary sun compass floating upright in the air: three thin engraved golden rings crossing each other, an outer ring with fine carved direction marks and small East Asian ornaments, in the centre a slender burning needle of fire pointing to the right, warm golden glow, elegant and precise, mostly empty and see-through inside the rings')
hu('duong_huong',320,64,'One very long thin straight horizontal line of burning golden light going from left to right, like a targeting line in the air: bright white gold core, soft orange glow around it, small sparks along it, the right end flaring into a small bright flame tip, the left end thin and fading')
hu('mua_xu',256,256,'A shimmering curtain of hundreds of small molten gold coins with square holes falling down like glittering rain, each coin glowing golden orange with a white glint, thin burning red threads linking some coins in garlands, embers and golden dust, denser at the top and scattering at the bottom')
hu('hao_xu',256,256,'A radiant fan-shaped halo of molten gold coins standing upright behind a dancer: many concentric arcs of small glowing gold coins with square holes strung on threads of fire, spreading like a peacock tail of coins, brightest at the centre bottom, flames licking along the outer edge, elegant and majestic')
hu('no_xu',192,160,'A burst of molten gold coins and fire sparks exploding outward from a small point, coins tumbling and spinning in every direction, white gold flash at the centre, orange flame wisps')
if __name__=='__main__':
    print(ai.mcp('get_balance',{}).split('\n')[1]); lam(S_+'/x6.png',sys.argv[2:] or None); print(ai.mcp('get_balance',{}).split('\n')[1])
