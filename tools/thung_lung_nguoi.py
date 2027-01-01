"""Hai người mới của Thung Lũng Hoa: Dì Ngải, Bé Cúc (zip PixelLab ở gen_ai/ban_do/moc/nguoi/) -> canh/nguoi/, chân dung ui/hoi_thoai/.   py -X utf8 tools/thung_lung_nguoi.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nguoi_cho as nc
from PIL import Image
import numpy as np
nc.ZD = 'gen_ai/ban_do/moc/nguoi/'
for t in ('di_ngai', 'be_cuc'):
    nc.lam(t); im = Image.open(f'canh/nguoi/{t}.png').convert('RGBA').crop((0, 160, 160, 320)); b = im.getbbox(); x = int(np.median(np.where(np.array(im)[b[1]:b[1] + 40, :, 3] > 127)[1])); r = 53
    o = Image.new('RGBA', (160, 160)); o.paste(im.crop((x - r // 2, b[1] - 3, x - r // 2 + r, b[1] - 3 + r)).resize((160, 160), 0), (0, 0)); nc.luu(o, f'ui/hoi_thoai/cd_{t}.png')
