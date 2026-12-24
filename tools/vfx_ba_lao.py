"""Hiệu ứng chiêu 2 quạt nam "Quạt Của Bà Lão" (gen_ai/ket_qua/thuy/ba_lao/). Không tự vẽ: khung chính create_image_pixen, chuyển động animate_image.
Luồng gió = nét bút sóng nước; mỗi hướng một hình riêng (e ngang, s thổi về phía người xem, n thổi ra xa), không xoay hình ngang.
   python tools/vfx_ba_lao.py khung [ten,...]   |   dong ten:anh[:cuoi] ..."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_hai_trieu as v
v.K = 'gen_ai/ket_qua/thuy/ba_lao/'; os.makedirs(v.K, exist_ok=True)
# Lời tả KHÔNG dùng chữ "fan", "Japanese wave painting": máy vẽ luôn cây quạt, bàn tay hoặc nhái tranh sóng nổi tiếng (bản 51-53).
_N = ' Only moving air and water, made of many long slender tapering flowing ribbons in white, pale cyan and deep blue with empty gaps between them, small round curls of foam at the ribbon ends, tiny droplets carried along. Airy, graceful, elegant. No object, no hand, no tool, no sea, no ground, no rectangular picture edge.'
_E = ' All ribbons begin together at one thin point at the left edge, flow to the right and spread apart, the curls are at the right end.'
_S = ' All ribbons begin together at one thin point at the top center and flow straight down, spreading apart to the left and right into a wide triangle, the round foam curls are in a row along the bottom.'
_B = ' All ribbons begin together at one thin point at the bottom center and flow straight up, spreading apart to the left and right into a wide upside-down triangle, the round foam curls are in a row along the top.'
v.KHUNG = {
    'tat_e': (160, 96, 'A short light gust of watery wind.' + _E + _N), 'tat_s': (128, 112, 'A short light gust of watery wind.' + _S + _N), 'tat_n': (128, 112, 'A short light gust of watery wind.' + _B + _N),
    'hat_e': (144, 144, 'A gust of watery wind sweeping upward: the ribbons start at the lower left corner, curve to the right and rise steeply up to the top right, like a big letter J lying open, with foam curls at the top.' + _N),
    'hat_s': (144, 128, 'A gust of watery wind lifting upward: many ribbons rise from a thin low line at the bottom, bend outward to the left and right and curl over at the top like an opening blossom of spray, symmetrical.' + _N),
    'dai_e': (336, 192, 'A magnificent gigantic gale of watery wind, dozens of layered long sweeping ribbons, powerful and beautiful.' + _E + ' Three large rolling foam curls at the right end.' + _N),
    'dai_s': (240, 240, 'A magnificent gigantic gale of watery wind, dozens of layered long sweeping ribbons, powerful and beautiful.' + _S + _N),
    'dai_n': (240, 240, 'A magnificent gigantic gale of watery wind, dozens of layered long sweeping ribbons, powerful and beautiful.' + _B + _N),
    'hut': (160, 112, 'Thin slender ribbons of wind and water mist converging from the wide right side to one point at the left edge, long delicate curved lines.' + _N),
}
# bản 71-73: dải gió ít, cong mềm, không đều tăm tắp (bản 61-63 của các hình nhỏ bị cứng như váy xếp ly)
_M = ' Just seven or eight slender ribbons of different lengths and thickness, each one softly S-curved and loose, some crossing, asymmetrical, each ending in a small round foam curl at a different distance.'
v.KHUNG.update({
    'tat_s': (128, 112, 'A light playful gust of watery wind blowing down the picture. The ribbons leave one thin point at the top center and flow down, opening to the left and right.' + _M + _N),
    'tat_n': (128, 112, 'A light playful gust of watery wind blowing up the picture. The ribbons leave one thin point at the bottom center and flow up, opening to the left and right.' + _M + _N),
    'hat_e': (160, 128, 'A playful gust of watery wind that flows to the right along the bottom and then swoops upward at the right side, ending in high rolling foam curls. The ribbons leave one thin point at the lower left corner.' + _M + _N),
    'hat_s': (160, 128, 'A playful gust of watery wind that blows down the picture from one thin point at the top center, then every ribbon swoops outward and curls back up at its end like a hook with a big rolling foam curl, on the left and the right.' + _M + _N),
    'hat_n': (160, 128, 'A playful gust of watery wind that rises from one thin point at the bottom center up the picture, the ribbons open to the left and right and end in big high rolling foam curls.' + _M + _N)})
# bản 81-84: vẽ đúng cỡ dùng trong game (không phải thu nhỏ, nét không vỡ), cùng kiểu với dai_*_6x đã ưng
_L = ' Layered long sweeping ribbons, powerful and beautiful, thick soft flowing shapes, not stiff, not evenly spaced.'
v.KHUNG.update({
    'dai_e': (208, 136, 'A magnificent gale of watery wind.' + _L + _E + ' Three big rolling foam curls at the right end.' + _N),
    'dai_s': (192, 144, 'A magnificent gale of watery wind.' + _L + _S + ' Big rolling foam curls.' + _N), 'dai_n': (192, 144, 'A magnificent gale of watery wind.' + _L + _B + ' Big rolling foam curls.' + _N),
    'tat_e': (112, 64, 'A light quick gust of watery wind.' + _L + _E + ' Two small rolling foam curls at the right end.' + _N),
    'tat_s': (104, 80, 'A light quick gust of watery wind.' + _L + _S + _N), 'tat_n': (104, 80, 'A light quick gust of watery wind.' + _L + _B + _N),
    'hat_e': (128, 104, 'A gust of watery wind rising steeply.' + _L + ' All ribbons begin together at one thin point at the lower left corner, flow right and sweep up in a curve to the upper right, where they end in big rolling foam curls.' + _N),
    'hat_s': (128, 96, 'A gust of watery wind.' + _L + ' All ribbons begin together at one thin point at the top center, flow down and then swoop outward and curl back up at both sides in big rolling foam curls.' + _N),
    'hat_n': (128, 104, 'A gust of watery wind rising.' + _L + ' All ribbons begin together at one thin point at the bottom center, rise up high and open to the left and right, ending in big rolling foam curls at the top.' + _N)})
# bản 91-96 của gió dọc: lời của dai_s_63 / dai_n_62 (mềm nhất), vẽ ở cỡ dùng thật
_K = ' The ribbons are loose, wavy and intertwined, of very different widths, the outline is rounded like a blossom, the big foam curls roll outward at different heights, not in a straight line.'
v.KHUNG.update({
    'dai_s': (192, 160, 'A magnificent gigantic gale of watery wind, layered long sweeping ribbons, powerful and beautiful.' + _S + _K + _N), 'dai_n': (192, 160, 'A magnificent gigantic gale of watery wind, layered long sweeping ribbons, powerful and beautiful.' + _B + _K + _N),
    'tat_s': (112, 88, 'A small light gust of watery wind, a few soft sweeping ribbons.' + _S + _K + _N), 'tat_n': (112, 88, 'A small light gust of watery wind, a few soft sweeping ribbons.' + _B + _K + _N)})
# dai_n 91-96 nhìn như cái cây (thân thẳng, cành tỏa) -> bản 101-106 theo lời của hat_n_82: dải dày, cuộn, ngọn bọt lớn
v.KHUNG['dai_n'] = (192, 160, 'A huge powerful gust of watery wind rushing up and away.' + _L + ' Broad thick curved ribbons begin together at one thin point at the bottom center, immediately spread wide, sweep up high and open to the left and right, ending in big rolling foam curls all along the rounded top, like a great cresting wave seen from behind. No trunk, no stem, no branches.' + _N)
_G = ' then the strands thin out and break into tiny droplets that drift on and fade away completely.'
v.DONG = {'tat_e': (8, 'The gust shoots quickly to the right, the curled tips roll over,' + _G), 'tat_s': (8, 'The gust shoots quickly down toward the viewer, the curled tips roll over,' + _G), 'tat_n': (8, 'The gust shoots quickly upward away from the viewer, the curled tips roll over,' + _G),
          'hat_e': (8, 'The wave of wind sweeps right and rises up high, its crest curls over,' + _G), 'hat_s': (8, 'The wave crests rise up high and curl over,' + _G), 'hat_n': (8, 'The wave crests rise up high and curl over,' + _G),
          'dai_e': (12, 'The huge gale rushes to the right, the long strands stream and ripple, the big wave crests at the right roll forward and curl over, spray flying.'), 'dai_s': (12, 'The huge gale rushes down toward the viewer, the long strands stream and ripple, the big wave crests at the bottom roll forward and curl over, spray flying.'),
          'dai_n': (12, 'The huge gale keeps its full shape and size while the water streams upward along the ribbons, the big foam crests at the top roll and curl over, spray flying, seamless loop.'),
          'hut': (8, 'The thin strands of wind flow to the left and are sucked into the point at the left edge, seamless loop.')}
for _h in 'esn': v.DONG['tan_' + _h] = (8, 'The gale loses its strength: the strands thin out, break into tiny curls and droplets that drift on in the same direction and fade away completely until nothing is left.')
v.DONG['dai_s'] = (12, 'The huge gale keeps its full shape and size while the water streams down along the ribbons, the foam curls at the bottom roll and curl over, spray flying, seamless loop.')
for _h, _w in (('s', 'down'), ('n', 'up')): v.DONG['tat_' + _h] = (8, f'The gust keeps its shape while the water streams quickly {_w} along the curved ribbons and the foam curls roll, then the ribbons get thinner and shorter and gently fade; they stay smooth ribbons and never turn into dots.')
# chọn 19/12: dai_e_83, dai_s_93, dai_n_62n (62 thu về 176), tat_e_84, tat_s_91, tat_n_81, hat_e_81, hat_s_81, hat_n_82; dai_s/dai_n gen có khung cuối = khung đầu để lặp; tan_* = từ khung 12 của dai_*
if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    if sys.argv[1] == 'khung':
        ts = sys.argv[2].split(',') if len(sys.argv) > 2 else list(v.KHUNG); bs = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [51, 52, 53]
        with ThreadPoolExecutor(14) as ex: list(ex.map(lambda a: v.khung(*a), [(t, s) for t in ts for s in bs]))
    else:
        with ThreadPoolExecutor(8) as ex: list(ex.map(lambda a: v.dong(*a.split(':')), sys.argv[2:]))
