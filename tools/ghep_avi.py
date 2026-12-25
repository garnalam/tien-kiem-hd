"""Ghép các khung jpg (tools/quay_map.gd) thành AVI MJPEG để tools/nen_video.ps1 nén ra MP4. py -I tools/ghep_avi.py <thư mục khung> <ra.avi> [fps]"""
import glob, os, struct, sys
ds = sorted(glob.glob(sys.argv[1] + '/*.jpg')); fps = int(sys.argv[3]) if len(sys.argv) > 3 else 30
d0 = open(ds[0], 'rb').read(); i = 2
while d0[i + 1] not in (0xC0, 0xC1, 0xC2): i += 2 + struct.unpack('>H', d0[i + 2:i + 4])[0]
cao, rong = struct.unpack('>HH', d0[i + 5:i + 9]); n = len(ds); lon = max(os.path.getsize(f) for f in ds)
k = lambda ten, b: ten + struct.pack('<I', len(b)) + b + (b'\0' if len(b) % 2 else b'')
avih = struct.pack('<14I', 1000000 // fps, lon * fps, 0, 0x10, n, 0, 1, lon, rong, cao, 0, 0, 0, 0)
strh = b'vidsMJPG' + struct.pack('<IHHIIIIIIII4H', 0, 0, 0, 0, 1, fps, 0, n, lon, 0xFFFFFFFF, 0, 0, 0, rong, cao)
strf = struct.pack('<IiiHH4sIiiII', 40, rong, cao, 1, 24, b'MJPG', rong * cao * 3, 0, 0, 0, 0)
hdrl = k(b'LIST', b'hdrl' + k(b'avih', avih) + k(b'LIST', b'strl' + k(b'strh', strh) + k(b'strf', strf)))
co = [os.path.getsize(f) for f in ds]; movi = 4 + sum(8 + c + c % 2 for c in co)
with open(sys.argv[2], 'wb') as f:
    f.write(b'RIFF' + struct.pack('<I', 4 + len(hdrl) + 8 + movi + 8 + 16 * n) + b'AVI ' + hdrl + b'LIST' + struct.pack('<I', movi) + b'movi')
    idx = b''; cho = 4
    for t, c in zip(ds, co):
        f.write(k(b'00dc', open(t, 'rb').read())); idx += b'00dc' + struct.pack('<III', 0x10, cho, c); cho += 8 + c + c % 2
    f.write(k(b'idx1', idx))
print('GHEP', n, 'khung', rong, cao, round(n / fps, 1), 'giay')
