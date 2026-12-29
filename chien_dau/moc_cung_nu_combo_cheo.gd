extends RefCounted
## Do tools/don_cheo.py tu tao: don danh thuong huong cheo cua "moc_cung_nu".
## Hang: (cheo xuong, cheo len) x (J, JJ, JJJ, hat tung, dam). Mat quay trai, cheo phai la lat guong.

const COT := 17
const HANG := 10

const DON := [
	{gio = [0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12], trung = 1, gong = [0, 1], vao_gong = 0, vao_phan = 0},
	{gio = [0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], trung = 1, gong = [0, 1], vao_gong = 0, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12], trung = 8, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], trung = 1, gong = [0, 1], vao_gong = 0, vao_phan = 0},
	{gio = [0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12], trung = 1, gong = [0, 1], vao_gong = 0, vao_phan = 0},
	{gio = [0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], trung = 1, gong = [0, 1], vao_gong = 0, vao_phan = 0},
	{gio = [0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], trung = 1, gong = [0, 1], vao_gong = 0, vao_phan = 0},
	{gio = [0.04, 0.04, 0.04, 0.04, 0.04, 0.04, 0.04, 0.04, 0.04, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12], trung = 9, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], trung = 1, gong = [0, 1], vao_gong = 0, vao_phan = 0},
	{gio = [0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12], trung = 1, gong = [0, 1], vao_gong = 0, vao_phan = 0},
]
