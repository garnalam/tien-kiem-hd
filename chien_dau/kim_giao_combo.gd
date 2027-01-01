extends RefCounted
## Do tools/nhan_vat_pixellab.py tu tao (hang 0-19: tools/don_ghep.py) cho "kim_giao". Cung thu tu hang voi combo.gd.

const COT := 17
const HANG := 20
const O_LECH := 16
const GIAO := true      # J chọc, JJ quét, JJJ chọc liên thanh: chien_dau/don_giao.gd; hàng 0-8 do gen_ai/phac_thao_hieu_ung/giao_1/ghep_game.py ghép
const HANG_VET := 18
const HANG_NGA := 18
const HANG_LUOT := 19
const CHI_NGANG := false
const CHIEU := "bach_diem"
const MAU := Color(1.25, 0.95, 0.4)

const DON := [
	{gio = [0.055, 0.055, 0.07, 0.07, 0.06, 0.07, 0.08, 0.09], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.07, 0.07, 0.06, 0.07, 0.08, 0.09, 0.1], vet = [false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.055, 0.055, 0.05, 0.034, 0.05, 0.034, 0.05, 0.034, 0.05, 0.034, 0.05, 0.034, 0.08, 0.08, 0.08, 0.09, 0.1], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 12, gong = [0, 1], vao_gong = 1, vao_phan = 4},
	{gio = [0.055, 0.055, 0.07, 0.07, 0.06, 0.07, 0.08, 0.09], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.07, 0.07, 0.06, 0.07, 0.08, 0.09, 0.1], vet = [false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.055, 0.055, 0.05, 0.034, 0.05, 0.034, 0.05, 0.034, 0.05, 0.034, 0.05, 0.034, 0.08, 0.08, 0.08, 0.09, 0.1], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 12, gong = [0, 1], vao_gong = 1, vao_phan = 4},
	{gio = [0.055, 0.055, 0.07, 0.07, 0.06, 0.07, 0.08, 0.09], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.07, 0.07, 0.06, 0.07, 0.08, 0.09, 0.1], vet = [false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.055, 0.055, 0.05, 0.034, 0.05, 0.034, 0.05, 0.034, 0.05, 0.034, 0.05, 0.034, 0.08, 0.08, 0.08, 0.09, 0.1], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 12, gong = [0, 1], vao_gong = 1, vao_phan = 4},
	{gio = [0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.05, 0.06, 0.075, 0.09], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 13, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.028, 0.05, 0.06, 0.075, 0.09], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 13, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.04, 0.04, 0.04, 0.04, 0.04, 0.04, 0.04, 0.04, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 9, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105], vet = [false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
]
