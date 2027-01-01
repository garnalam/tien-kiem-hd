"""Phu Xe: NPC dua nguoi choi sang vung khac (canh/phu_xe/). Ve bang PixelLab, cung kieu voi nguoi trong cho (tools/kim_nguoi.py).
   PIXELLAB_KHOA=2 python tools/phu_xe_ve.py tao | xem | dong | tai      (o thu muc project)
   tao: tao nguoi 8 huong; xem: tinh trang; dong: gen dung (tho) 3 huong + vay tay; tai: tai ZIP -> gen_ai/ban_do/phu_xe/phu_xe.zip"""
import os, re, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf8')
from cuoi_ngua_ai import mcp, TOK
D = 'gen_ai/ban_do/phu_xe/'
TA = ('chibi xianxia RPG townsfolk, friendly middle-aged male carriage driver of an ancient Chinese relay station, short black beard, '
      'warm smile, black hair in a topknot tied with a bright red headband, dark teal short jacket with cream collar over a cream shirt, '
      'wide brown leather belt with a small brass bell, rolled sleeves, dark brown trousers, tall leather boots, '
      'one hand holding a short coiled brown leather horse whip against his hip, the other hand empty and relaxed, standing straight facing the viewer')
def ma(): return open(D + 'id.txt').read().strip()
v = sys.argv[1]
if v == 'du': print(mcp('get_balance', {}))
if v == 'tao':
    t = mcp('create_character', dict(description=TA, name='phu_xe', mode='v3', size=112, view='low top-down')); print(t)
    open(D + 'id.txt', 'w').write(re.search(r'[0-9a-f]{8}-[0-9a-f-]{27}', t)[0])
if v == 'xem': print(mcp('get_character', dict(character_id=ma()))[:3000])
if v == 'dong':
    TH = 'stands in place and breathes calmly, chest and shoulders rise and fall slightly, feet planted and not moving, coiled whip stays still at his hip, ending in the same pose it starts'
    VAY = 'stands in place with feet planted, raises his empty hand beside his head and waves a friendly greeting side to side twice, then lowers the hand back down, the other hand keeps the coiled whip still at his hip'
    print(mcp('animate_character', dict(character_id=ma(), mode='v3', action_description=TH, animation_name='dung', directions=['south', 'north', 'west'], frame_count=8)))
    print(mcp('animate_character', dict(character_id=ma(), mode='v3', action_description=VAY, animation_name='rieng', directions=['south'], frame_count=8)))
if v == 'tai':
    subprocess.run(['curl', '-sL', '-m', '90', '-o', D + 'phu_xe.zip', '-H', f'Authorization: Bearer {TOK}', f'https://api.pixellab.ai/mcp/characters/{ma()}/download'])
    import zipfile; print('\n'.join(zipfile.ZipFile(D + 'phu_xe.zip').namelist()))
