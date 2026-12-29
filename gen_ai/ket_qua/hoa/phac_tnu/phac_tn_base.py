# Máy phác cho Hỏa phi tiêu nam Dạ Ảnh: ng = dáng người theo ảnh gốc, hu = hiệu ứng rời
import sys; S_=sys.argv[1]; sys.path.insert(0,'tools'); import cuoi_ngua_ai as ai, re, os, glob
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
R=''; ref=ai.tai_len('gen_ai/don_moi/hoa_tieu4_nam/goc_south.png'); D={}; T={}
N=('This exact young man (same face, spiky auburn red hair tied in a high ponytail, red headband with a small gold plate, black cloth mask over nose and mouth, long red ribbons, black and dark crimson night assassin outfit with gold trim, red sash, gold and black boots), same chibi pixel art style, same body size about 64 pixels tall, full body from head to feet, {}. '
 'His weapon is the same huge four-bladed shuriken: dark iron with glowing orange-red edges and a round red-black centre, same size as in the reference. Silent, precise, deadly calm assassin movement, eyes sharp and narrow above the mask. Whole picture fits inside with empty margin. Transparent background, nothing else.')
SR='seen from the side facing right, '
Y=' Exquisite highly detailed pixel art game effect, elegant like an East Asian painting, high contrast, transparent background, nothing else, no character, no weapon, everything inside the picture with empty margin, nothing cut off.'
def chay(t,ten):
    a=dict(T[t] if t in T else D[t]); n=a.pop('n'); r=ai.mcp('create_image_pro',a); m=re.search(r'job_id"?\W+([0-9a-f-]{36})',r)
    if not m: print(t,r[:400]); return
    ai.cho_xong(m.group(1),R+ten+'_{}.png',n); print(t,flush=True)
def ng(t,w,h,d,seed=411): D[t]=dict(description=N.format(d),width=w,height=h,no_background=True,seed=seed,n=4,reference_images=[{'url':ref,'usage':'face, mask, hair, outfit, shuriken weapon, size and pixel art style of the man'}])
def hu(t,w,h,d,n=1,seed=411): T[t]=dict(description=d+Y,width=w,height=h,no_background=True,seed=seed,n=n)
def xem(ra,ds=None):
    fs=sorted(sum([glob.glob(R+t+'_?.png') for t in (ds or list(D)+list(T))],[])); V=Image.new('RGB',(8*300,(len(fs)+7)//8*300),(64,80,60)); d=ImageDraw.Draw(V)
    for i,f in enumerate(fs):
        a=Image.open(f).convert('RGBA'); z=min(1.75,296/a.width,286/a.height); a=a.resize((int(a.width*z),int(a.height*z)),0); V.paste(a,(i%8*300,i//8*300+12),a); d.text((i%8*300+3,i//8*300),os.path.basename(f),fill='white')
    V.save(ra); print(len(fs))
def lam(ra,ds=None):
    os.makedirs(R,exist_ok=True)
    with ThreadPoolExecutor(17) as ex:
        for j in [ex.submit(chay,t,t) for t in (ds or list(D)+list(T))]:
            try: j.result()
            except BaseException as e: print('loi',repr(e)[:200])
    xem(ra,ds)
