extends RefCounted
## Phông chữ chung của game: Ark Pixel 12px (OFL, github.com/TakWolf/ark-pixel-font), đủ tiếng Việt.
## Phông pixel chỉ nét khi cỡ là bội của 12, nên mọi cỡ chữ đi qua co(): to thì 24, nhỏ thì 12 (rất to thì 36).

static func co(x: int) -> int:
	if x >= 32:
		return 36
	return 24 if x >= 19 else 12


## Cỡ to nhất (24 hoặc 12) mà chữ vẫn vừa bề ngang rong.
static func vua(f: Font, chu: String, x: int, rong: float) -> int:
	var c := co(x)
	while c > 12 and f.get_string_size(chu, HORIZONTAL_ALIGNMENT_LEFT, -1, c).x > rong:
		c -= 12
	return c
