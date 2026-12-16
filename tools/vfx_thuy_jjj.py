"""Hiệu ứng JJJ Thủy trượng: gen chuyển động từ hình gốc gen_ai/ket_qua/thuy/jjj_moi/*.png (PixelLab pixminimax, khoá khung đầu/cuối)."""
import os, re, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import don_gen as dg
O = 'gen_ai/ket_qua/thuy/jjj_moi/'


def gui(dau, cuoi, n, mo, chu, view='side', huong=None):
    q = dict(first_frame_url=dg.ai.tai_len(O + dau), description=mo, frame_count=n, subject_description=chu, view=view, initial_pose='at rest')
    if cuoi: q['last_frame_url'] = dg.ai.tai_len(O + cuoi)
    if huong: q['direction'] = huong
    t = dg.ai.mcp('animate_image_pixminimax', q); m = re.search(r'job_id"?\W+([0-9a-f-]{36})', t)
    if not m: raise SystemExit(t[:500])
    print(dau, '->', cuoi, (re.search(r'cost[^\n]*', t) or re.search('.*', t)).group(0)[:80], flush=True); return m.group(1)


def lay(job, ra, n):
    os.makedirs(O + ra, exist_ok=True)
    for k in [n] + list(range(n)):
        for _ in range(40):
            if subprocess.run(['curl', '-sS', '-L', '--fail', '-o', f'{O}{ra}/{k:02d}.png', f'https://api.pixellab.ai/mcp/images/{job}/download?index={k}'], capture_output=True).returncode == 0: break
            time.sleep(10)


def tam():
    """Tấm cho game: thuy_truong_jjj_no (nổ nước, user chọn 15/12) và thuy_truong_jjj_vong (vòng sóng dưới đuôi trượng).
    Ô 136x136, tâm vòng trên mặt đất ở (68, 100). Con sóng cuộn a_len/a_tan để dành JJJ Thủy trượng nữ."""
    import glob
    from PIL import Image
    L = lambda k: [Image.open(p).convert('RGBA') for p in sorted(glob.glob(O + k + '/*.png'))]
    for ten, F in (('no', L('b_len')[2:] + L('b_tan')[1:]), ('vong', L('b_tan')[7:])):
        c = 5; h = -(-len(F) // c); W = Image.new('RGBA', (c * 136, h * 136))
        for i, f in enumerate(F): W.alpha_composite(f, (i % c * 136, i // c * 136))
        W.save(f'chien_dau/thuy_truong_jjj_{ten}.png'); print(ten, len(F), 'khung', c, 'x', h)


if __name__ == '__main__': tam()


def tam_k():
    """thuy_truong_k_cau.png: ngục nước K, ô 148, tâm cầu (77, 75): 0-7 tụ lại, 8-13 xoay (lặp), 14-16 bóp lại."""
    import glob
    from PIL import Image
    L = lambda k: [Image.open(p).convert('RGBA') for p in sorted(glob.glob('gen_ai/ket_qua/thuy/k_moi/' + k + '/*.png'))]
    F = L('tu')[1:] + L('xoay')[1:7] + L('vo_hoa')[1:4]; W = Image.new('RGBA', (6 * 148, 3 * 148))
    for i, f in enumerate(F): W.alpha_composite(f.crop((0, 0, 148, 148)), (i % 6 * 148, i // 6 * 148))
    W.save('chien_dau/thuy_truong_k_cau.png'); print('k_cau', len(F))


if __name__ == '__main__': tam_k()
