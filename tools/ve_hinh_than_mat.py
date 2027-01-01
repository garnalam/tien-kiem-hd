"""Vẽ các hình nhỏ của Hội Nhóc và dấu nhiệm vụ (ui/than_mat/hinh/*.png). Không cần thư viện ngoài.
Chạy ở gốc dự án: python tools/ve_hinh_than_mat.py"""
import struct, zlib, os
RA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ui", "than_mat", "hinh")
VIEN = (42, 18, 16, 255)

def ghi(ten, luoi, bang, dam=None, vien=VIEN):
    rong = max(map(len, luoi)); luoi = [r.ljust(rong, ".") for r in luoi]
    W, H = rong + 2, len(luoi) + 2
    px = [[(0, 0, 0, 0)] * W for _ in range(H)]
    co = lambda x, y: 0 <= y < len(luoi) and 0 <= x < rong and luoi[y][x] != "."
    for y in range(H):
        for x in range(W):
            if co(x - 1, y - 1):
                c = bang[luoi[y - 1][x - 1]]
                if dam:                                   # sáng ở trên, đậm dần xuống dưới
                    t = (y - 1) / max(1, len(luoi) - 1)
                    c = tuple(round(a + (b - a) * t) for a, b in zip(c, dam))
                px[y][x] = (*c[:3], 255)
            elif any(co(x - 1 + i, y - 1 + j) for i in (-1, 0, 1) for j in (-1, 0, 1)):
                px[y][x] = vien
    tho = b"".join(b"\0" + b"".join(bytes(p) for p in r) for r in px)
    khuc = lambda k, d: struct.pack(">I", len(d)) + k + d + struct.pack(">I", zlib.crc32(k + d))
    with open(os.path.join(RA, ten + ".png"), "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + khuc(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 6, 0, 0, 0)) + khuc(b"IDAT", zlib.compress(tho, 9)) + khuc(b"IEND", b""))

HOI = ["..######..", ".########.", "####..####", "###....###", "###....###", "......####", ".....####.", "....####..", "...####...", "...###....", "...###....", "..........", "...###....", "...###....", "...###...."]
THAN = [".####.", "######", "######", "######", "######", ".####.", ".####.", ".####.", "..##..", "..##..", "......", "......", ".####.", ".####.", ".####."]
ghi("dau_hoi", HOI, {"#": (255, 238, 130)}, (246, 164, 30))
ghi("dau_hoi_toi", HOI, {"#": (150, 146, 140)}, (92, 88, 88))
ghi("dau_than", THAN, {"#": (255, 238, 130)}, (246, 164, 30))
ghi("thuyen_giay", ["..........w..........", ".........wws.........", "........wwwss........", ".......wwwwsss.......", "......wwwwwssss......", "w....wwwwwwsssss....s", "www.wwwwwwwssssss.sss",
    ".wwwwwwwwwwwwwwsssss.", "..wwwwwwwwwwwwsssss..", "...wwwwwwwwwwsssss...", "....bbbbbbbbbbbbb...."], {"w": (250, 250, 244), "s": (190, 212, 232), "b": (132, 164, 200)})
DEN = ["....kk....", "...k..k...", "...kkkk...", "..gggggg..", ".rrrrrrrr.", "rrhrrrrdrr", "rhhrrrrddr", "rhhrrrrddr", "rhhrrrrddr", "rrhrrrrdrr", ".rrrrrrrr.", "..gggggg..", "....gg....", "....yy....", "....yy....", "....yy...."]
ghi("den_tat", DEN, {"k": (70, 56, 50), "g": (112, 92, 62), "r": (104, 92, 92), "h": (128, 116, 114), "d": (78, 68, 70), "y": (112, 98, 78)})
ghi("den_sang", DEN, {"k": (92, 60, 44), "g": (236, 186, 74), "r": (255, 150, 52), "h": (255, 240, 160), "d": (224, 84, 40), "y": (250, 196, 84)})
CAY = ["......ll......", ".....llll.....", ".ll..lldl..ll.", "llll.ldd..llll", "lldll.t..lldll", ".lddl.t.lddl..", "...dd.t.dd....", "....ttttt.....", "......t.......", "......t.......", "....eeeee.....", "..eeeefeeee...", ".eefeeeeefee.."]
HEO = ["..............", "......l.......", ".....ll.......", ".....dt.......", "......t.......", ".lll..t..lll..", "llddt.t.tddll.", "ld..ttttt..dl.", "d.....t.....d.", "......t.......", "....eeeee.....", "..eeeefeeee...", ".eefeeeeefee.."]
ghi("cay_xanh", CAY, {"l": (134, 214, 76), "d": (70, 150, 60), "t": (126, 88, 52), "e": (104, 72, 48), "f": (140, 102, 70)})
ghi("cay_heo", HEO, {"l": (190, 164, 84), "d": (140, 112, 60), "t": (116, 88, 62), "e": (150, 122, 90), "f": (176, 148, 112)})
print("xong", len(os.listdir(RA)))
