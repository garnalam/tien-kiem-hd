# Chất liệu vệt đại kiếm + tia chạm + dấu mai cho kiếm nam (hiệu ứng chỉ bám lưỡi kiếm). PIXELLAB_KHOA=2 python .../gen_vet.py
import sys; sys.path[:0] = ['tools', 'gen_ai/ket_qua/tho/rnu2']
from giap import job
from concurrent.futures import ThreadPoolExecutor
R = 'gen_ai/ket_qua/kim/lam_lai/kiem_nam/vet/'; _ = ' Crisp detailed pixel art game effect, transparent background, no character, no weapon, no text.'
_T = ' One straight horizontal ribbon filling the whole width, top edge is a razor thin white-hot line, tapering to a point at the left end, brightest at the right end.'
H = {'thep': ((256, 64), 'Sword slash trail made of polished silver steel: many fine flowing parallel engraved lines of silver and pale lavender blue, with thin threads of pure gold woven in.' + _T),
     'vang': ((256, 64), 'Sword slash trail of liquid gold and white light: smooth layered bands from white-hot through bright gold to deep amber, with fine silver threads flowing along it.' + _T),
     'cham': ((96, 96), 'Sword impact flash seen from the side: a sharp slim four-pointed white-hot star with long thin gold spikes and small flying steel sparks around it.'),
     'mai': ((128, 128), 'A five-petal plum blossom drawn by five sword thrusts: each petal is one elegant curved stroke of white-gold light with a rosy inner glow, slim gold stamens in the centre, front view, translucent, luminous.'),
     'lua': ((128, 64), 'A fan of long bright white, gold and orange metal grinding sparks flying from the right bottom corner to the upper left, like a heavy steel blade scraping on stone.')}
_V = ' One single perfectly horizontal streak filling the whole width of the picture, brightest and widest at the right end, tapering to nothing at the left end. High quality pixel art game effect, crisp pixels, rich shading, no object, no character, no text, transparent background.'
V2 = {'bac': 'A long flowing streak of liquid silver mercury and cold white light made of many fine parallel silky strands: razor-thin brilliant white upper edge, polished silver body, lavender blue shadows below, three hair-thin threads of pure gold woven in, strands separating at the left.',
      'kimbac': 'A long flowing streak of liquid gold and silver wind: brilliant white upper edge, bright polished gold band, then a silver band, then thin deep amber strands below that separate and curl like brush strokes at the left end, tiny gold flecks drifting off.',
      'luoi': 'A very sharp slender crescent-like streak of white-hot light with a clean golden rim under it and a soft translucent pale lavender veil hanging below that fades downward in fine flowing lines.'}
if __name__ == '__main__' and sys.argv[1:] == ['v2']:
    with ThreadPoolExecutor(9) as ex: list(ex.map(lambda v: job('create_image_pixen', dict(description=V2[v[0]] + _V, width=256, height=64, no_background=True, seed=v[1]), f'{R}{v[0]}_{v[1]}_' + '{}.png'), [(k, s) for k in V2 for s in (1, 2, 3)]))
elif __name__ == '__main__':
    with ThreadPoolExecutor(15) as ex: list(ex.map(lambda v: job('create_image_pixen', dict(description=H[v[0]][1] + _, width=H[v[0]][0][0], height=H[v[0]][0][1], no_background=True, seed=v[1]), f'{R}{v[0]}_{v[1]}_' + '{}.png'), [(k, s) for k in H for s in (1, 2, 3)]))
