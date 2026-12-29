# Phac lan 3 chieu 2 phi tieu nu Nhat Sa (user 22/12 bo Luot Con: "chả thấy phi tiêu có tác dụng gì"). Ca 3 huong: phi tieu tu danh.
# A Tu Phuong Tiep Tieu (nem, chay vong, bat, nem lai tu 4 phia), B Xe Sa Mac (mai tieu tren cat cho nong roi nem mot duong thang xe doi cat), C Tam Ky Thu (3 phat nem la mat).
import re, sys
S_=sys.argv[1]; b=open('gen_ai/ket_qua/hoa/phac_tnu/phac_tn_base.py',encoding='utf8').read(); exec(b)
R='gen_ai/ket_qua/hoa/phac_tnu/'
ref=ai.tai_len('gen_ai/don_moi/hoa_tieu4/khoa/tay_khong_south_104.png'); rong=ai.tai_len('gen_ai/ket_qua/hoa/rong_thuc/p_chom_1_0.png')
N=('This exact young woman (same face, warm brown eyes, no mask, long wavy dark auburn hair with a high bun, small golden crown hairpin, red headband with gold flame, red ribbon, cream fur collar, sleeveless dark bodice, gold belt, red skirt panels with gold flame hem, black and gold bracers, red gold boots), same chibi pixel art style, same body size about 64 pixels tall, full body from head to feet, {}. '
 'Unarmed desert dancer, bare empty hands, proud, graceful and powerful, hair and skirt flowing with the motion. Whole picture fits inside with empty margin. Transparent background, nothing else.')
def ng(t,d,seed=613): D[t]=dict(description=N.format(d),width=168,height=144,no_background=True,seed=seed,n=2,reference_images=[{'url':ref,'usage':'face, hair, crown, outfit, colours, size and pixel art style of the woman'}])
def hu(t,w,h,d,seed=613): T[t]=dict(description=d+Y,width=w,height=h,no_background=True,seed=seed,n=1,reference_images=[{'url':rong,'usage':'only the pixel art rendering style: dark outlines, glowing orange-red-gold fire shading; do not draw this dragon'}])
ng('k_truot','seen from the side facing left, sliding fast on one knee across the sand, body leaning far back, one arm reaching high up with the open hand as if catching something flying, other hand trailing on the ground, sand spraying, hair streaming')
ng('k_sau','seen from the side, her body and face turned to the left, the right arm swung behind her back with the open hand flicking out far to the right, looking back over her shoulder to the right with a sly confident smile, skirt swirling')
ng('k_lon','seen from the side facing right, in the middle of a one-handed cartwheel, upside down supported on one hand on the ground, legs split wide apart high in the air, the other arm flung forward with the open hand, hair hanging down')
hu('vet_bay',320,64,'One long straight horizontal trail left in the air behind a very fast spinning blade flying to the right: a sharp bright white gold cutting line in the centre, molten sand grains and small embers spiralling around it, thin orange flames, the right end bright and pointed, the left end thinning into golden dust')
hu('xe_cat',320,176,'Seen from a high three quarter view: a long straight furrow ploughed through the desert from left to right by something very fast, the burning golden sand thrown up and peeled to both sides into two long low curling walls of sand and fire, like the sea parting, bright glowing molten line along the bottom of the furrow, sand spray and embers flying off the curling tops')
hu('trung_cat',128,128,'A sharp slash impact flash: one bright white gold diagonal cut line with a burst of molten sand grains, small embers and a few flame wisps spraying out from the cut')
if __name__=='__main__':
    print(ai.mcp('get_balance',{}).split('\n')[1]); lam(S_+'/x7.png',sys.argv[2:] or None); print(ai.mcp('get_balance',{}).split('\n')[1])
