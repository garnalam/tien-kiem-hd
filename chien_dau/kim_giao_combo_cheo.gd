extends RefCounted
## Do tools/don_cheo.py tu tao: don danh thuong huong cheo cua "kim_giao".
## Hang: (cheo xuong, cheo len) x (J, JJ, JJJ, hat tung, dam). Mat quay trai, cheo phai la lat guong.
## J, JJ, JJJ ghép lại từ khung cũ: gen_ai/phac_thao_hieu_ung/giao_1/ghep_game.py

const COT := 17
const HANG := 10

const DON := [
	{gio = [0.055, 0.055, 0.07, 0.07, 0.06, 0.07, 0.08, 0.09], trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.07, 0.07, 0.06, 0.07, 0.08, 0.09, 0.1], trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.055, 0.055, 0.05, 0.034, 0.05, 0.034, 0.05, 0.034, 0.05, 0.034, 0.05, 0.034, 0.08, 0.08, 0.08, 0.09, 0.1], trung = 12, gong = [0, 1], vao_gong = 1, vao_phan = 4},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12], trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.055, 0.055, 0.07, 0.07, 0.06, 0.07, 0.08, 0.09], trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.07, 0.07, 0.06, 0.07, 0.08, 0.09, 0.1], trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.055, 0.055, 0.05, 0.034, 0.05, 0.034, 0.05, 0.034, 0.05, 0.034, 0.05, 0.034, 0.08, 0.08, 0.08, 0.09, 0.1], trung = 12, gong = [0, 1], vao_gong = 1, vao_phan = 4},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12], trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
]
