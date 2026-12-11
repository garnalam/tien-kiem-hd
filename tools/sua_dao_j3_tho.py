"""Sửa màu lưỡi đao của nữ song đao Thổ. Ở vài khung, AI vẽ lưỡi đao màu nâu như gỗ,
trong khi các khung khác là thép trắng. Script tô lại các lưỡi đó thành màu thép.
  - J3_song_ngang (west), khung 7..11: một thanh nâu chĩa sang trái
  - J3_song_len (north), khung 2..12: cả hai thanh nâu
  - J1_song_len_v3 (north), khung đang cầm đao: cả hai thanh nâu cam
Bản gốc giữ ở nu_song_dao/goc_sua/... (ngoài thư mục dl, vì tool dựng đọc mọi file trong thư mục khung); script luôn tô từ .goc nên chạy lại bao nhiêu lần cũng được.
Phải chạy lại sau mỗi lần tải lại dl."""
import os
import shutil
from collections import deque
from PIL import Image

ND = os.path.join(os.path.dirname(__file__), '..', 'gen_ai', 'ket_qua', 'tho', 'nu_song_dao')
GOC = os.path.join(ND, 'dl', 'Idle', 'animations')
SAO = os.path.join(ND, 'goc_sua', 'Idle', 'animations')
# màu nâu -> màu thép (theo độ sáng, lấy từ đao thép của J2_song_len)
THEP = {(187, 117, 64): (253, 252, 250), (168, 112, 53): (215, 213, 210), (143, 92, 51): (215, 213, 210),
        (114, 73, 52): (215, 213, 210), (104, 65, 51): (175, 172, 172), (85, 52, 44): (141, 139, 137),
        (66, 40, 37): (128, 126, 124)}
THEP_TRAI = {(114, 73, 52): (235, 216, 166), (104, 65, 51): (222, 206, 164), (143, 92, 51): (235, 216, 166),
             (85, 52, 44): (196, 186, 160), (72, 33, 46): (251, 255, 254), (61, 29, 41): (196, 186, 160)}

# (thư mục, khung, bảng màu, hàm "được phép tô" (x, y, w, h), hàm "điểm gieo")
VIEC = [
    ('J3_song_ngang/west', range(7, 12), THEP_TRAI,
     lambda x, y, w, h: x < 64, lambda x, y, w, h: x < 40),
    ('J3_song_len/north', (2, 3, 11, 12), THEP,
     lambda x, y, w, h: abs(x - w // 2) >= 12, lambda x, y, w, h: abs(x - w // 2) >= 24),
    # khung giơ đao / ngồi thụp: lưỡi sát người hơn
    ('J3_song_len/north', range(4, 11), THEP,
     lambda x, y, w, h: abs(x - w // 2) >= 15, lambda x, y, w, h: abs(x - w // 2) >= 17),
    ('J1_song_len_v3/north', (2, 3, 4, 5, 6, 7, 10, 11, 12), THEP,
     lambda x, y, w, h: abs(x - w // 2) >= 12, lambda x, y, w, h: abs(x - w // 2) >= 24),
]


def sua(thu_muc, i, bang, duoc, gieo):
    duong = os.path.join(GOC, thu_muc, 'frame_%03d.png' % i)
    goc = os.path.join(SAO, thu_muc, 'frame_%03d.png' % i)
    os.makedirs(os.path.dirname(goc), exist_ok=True)
    if os.path.exists(duong + '.goc'):          # dọn bản sao cũ nằm trong dl
        if not os.path.exists(goc):
            os.replace(duong + '.goc', goc)
        else:
            os.remove(duong + '.goc')
    if not os.path.exists(goc):
        shutil.copy(duong, goc)
    im = Image.open(goc).convert('RGBA')
    px = im.load()
    w, h = im.size
    la = lambda x, y: px[x, y][3] > 0 and px[x, y][:3] in bang and duoc(x, y, w, h)
    hang = deque((x, y) for x in range(w) for y in range(h) if la(x, y) and gieo(x, y, w, h))
    da = set(hang)
    while hang:
        x, y = hang.popleft()
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                n = (x + dx, y + dy)
                if 0 <= n[0] < w and 0 <= n[1] < h and n not in da and la(*n):
                    da.add(n)
                    hang.append(n)
    for x, y in da:
        px[x, y] = bang[px[x, y][:3]] + (px[x, y][3],)
    im.save(duong)
    return len(da)


if __name__ == '__main__':
    for thu_muc, khung, bang, duoc, gieo in VIEC:
        print(thu_muc, [sua(thu_muc, i, bang, duoc, gieo) for i in khung])
