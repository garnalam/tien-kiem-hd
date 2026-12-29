"""Dáng trúng đòn thêm cho quái (20/12): gồng cứng (khung), khuỵu rồi nằm rạp (guc), díp mắt rồi ngủ (ngu). Con cóc đã có ở sinh_lien/coc_*. Ra: gen_ai/ket_qua/quai_pu/<loai>_<kieu>[_seed]/.
   python tools/vfx_quai_pu.py [loai_kieu,...] [seed,...]"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuoi_ngua_ai as ai; from concurrent.futures import ThreadPoolExecutor; from PIL import Image
K = 'gen_ai/ket_qua/quai_pu/'; os.makedirs(K, exist_ok=True)
CON = {'ma': (0, 'The dark horned demon with shaggy hair, blade arm and tail'), 'khi': (1, 'The brown monkey')}
Z = ' It stays at exactly the same place, feet or body always touching the ground, same size, same colors. No marks, no lines, no stars, no effects drawn around it.'
KIEU = {'khung': (8, 'flinches from a heavy blow: its head jerks back, eyes squeezed shut, shoulders pulled up, then it stands frozen stiff with the whole body tense and trembling.'),
        'guc': (12, 'is struck: it stiffens and stands frozen in pain, then its knees buckle, it sinks down onto its knees, falls forward, and ends lying completely flat on its belly on the ground, unconscious and motionless.'),
        'ngu': (12, 'slowly becomes drowsy: its eyelids droop, its head sways gently and sinks lower and lower, its arms hang loose, then it sits down, lies down on the ground on its side and curls up fast asleep with closed eyes.')}


def mot(a):
    con, kieu, seed = a; hang, ten = CON[con]; n, loi = KIEU[kieu]; q = Image.open('chien_dau/quai.png').convert('RGBA'); p = f'{K}{con}0.png'; q.crop((0, hang * 72, 96, hang * 72 + 72)).save(p)
    r = ai.mcp('animate_image', dict(first_frame_url=ai.tai_len(p), action=f'{ten} {loi}{Z}', frame_count=n, no_background=True, seed=seed)); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', r)
    if not m: print(a, r[:300]); return
    d = f'{K}{con}_{kieu}_{seed}/'; os.makedirs(d, exist_ok=True); ai.cho_xong(m.group(1), d + '{}.png', n + 1); [os.replace(f'{d}{i}.png', f'{d}{i:02}.png') for i in range(n + 1)]; print(a, 'xong', flush=True)


if __name__ == '__main__':
    ts = [x.split('_') for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else [(c, k) for c in CON for k in KIEU]; ss = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else (1, 2)
    for c in CON: pass
    with ThreadPoolExecutor(6) as ex: list(ex.map(mot, [(c, k, s) for c, k in ts for s in ss]))
