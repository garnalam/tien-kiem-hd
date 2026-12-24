# Phac lai chieu 5 phi tieu nu Nhat Sa (user 22/12: bo Van Thien Kiep Hoa, muon mot chieu BUFF sieu manh sieu ngau). 3 huong:
# A Nhat Thuc (giua trua troi toi lai, chi con co sang vien vang), B Cat Chay Nguoc (dong ho cat lon lat nguoc, dia cham lai, co nhanh), C Loi Bao Truoc (dong dau tieu vang len tung dich, tieu tu tim toi).
import re, sys
S_=sys.argv[1]; b=open('gen_ai/ket_qua/hoa/phac_tnu/phac_tn_base.py',encoding='utf8').read(); exec(b)
R='gen_ai/ket_qua/hoa/phac_tnu/'
ref=ai.tai_len('gen_ai/don_moi/hoa_tieu4/khoa/tay_khong_south_104.png'); rong=ai.tai_len('gen_ai/ket_qua/hoa/rong_thuc/p_chom_1_0.png')
N=('This exact young woman (same face, warm brown eyes, no mask, long wavy dark auburn hair with a high bun, small golden crown hairpin, red headband with gold flame, red ribbon, cream fur collar, sleeveless dark bodice, gold belt, red skirt panels with gold flame hem, black and gold bracers, red gold boots), same chibi pixel art style, same body size about 64 pixels tall, full body from head to feet, {}. '
 'Unarmed desert dancer, bare empty hands, proud, graceful and powerful, hair and skirt flowing with the motion. Whole picture fits inside with empty margin. Transparent background, nothing else.')
Y=' Exquisite highly detailed pixel art game effect, majestic, high contrast, transparent background, nothing else, no character, no weapon, everything inside the picture with empty margin, nothing cut off.'
def ng(t,d,seed=711): D[t]=dict(description=N.format(d),width=168,height=144,no_background=True,seed=seed,n=2,reference_images=[{'url':ref,'usage':'face, hair, crown, outfit, colours, size and pixel art style of the woman'}])
def hu(t,w,h,d,seed=711): T[t]=dict(description=d+Y,width=w,height=h,no_background=True,seed=seed,n=1,reference_images=[{'url':rong,'usage':'only the pixel art rendering style: dark outlines, glowing orange-red-gold fire shading; do not draw this dragon'}])
P='seen from the side facing right, '
# A Nhat Thuc
ng('m_ngua','facing the viewer, standing tall with her face tilted up to the sky, both arms lowered and opened slightly away from her body with palms turned outward, hair and skirt lifting upward as if a strong warm wind rises from below, eyes closed, serene')
ng('m_hao','facing the viewer, proud powerful stance with feet apart, chin up, eyes glowing bright gold, her whole body outlined by a thin blazing white-gold rim of fire like the corona of the sun, small golden flame wisps rising from her shoulders, hair floating')
hu('nhat_thuc',256,256,'A total solar eclipse in the sky: a perfectly round pitch black disc of the moon in the centre, surrounded by a blazing white-gold corona with long elegant streamers of golden fire flaring outward in all directions, a thin brilliant ring of light hugging the black disc, a few bright pearl-like beads of light on its edge, awe-inspiring and majestic')
# B Cat Chay Nguoc
ng('n_da',P+'high spinning back kick in mid air, one leg extended high up and forward, body leaning back, arms flung wide, hair and skirt whirling')
hu('dong_ho',192,256,'A giant majestic ancient hourglass standing upright: an ornate golden frame with carved desert and East Asian ornaments and four slender golden pillars, two large clear glass bulbs, the top bulb full of glowing molten golden fire sand, a thin bright stream of burning sand falling through the narrow neck into the bottom bulb, warm golden glow')
hu('dong_ho_nguoc',192,256,'A giant majestic ancient hourglass standing upright: an ornate golden frame with carved desert and East Asian ornaments and four slender golden pillars, two large clear glass bulbs, the burning golden sand is flowing UPWARD against gravity, a bright stream of glowing sand grains rising from the bottom bulb through the narrow neck into the top bulb, golden sparks floating upward, magical time reversal glow')
# C Loi Bao Truoc
ng('p_bao',P+'calling out loudly: one hand cupped beside her open mouth, the other arm stretched straight forward with the index finger pointing at a target, confident playful smile, chin up')
hu('dau_an',128,128,'A floating burning sigil seal: an elegant emblem shaped like a four-bladed shuriken seen flat from the front, drawn with thin flowing lines of bright golden fire, a small ring of tiny flames around it, a glowing red-gold dot in the centre, light and see-through, like a mark of fate')
if __name__=='__main__':
    print(ai.mcp('get_balance',{}).split('\n')[1]); lam(S_+'/x7.png',sys.argv[2:] or None); print(ai.mcp('get_balance',{}).split('\n')[1])
