extends RefCounted
## Do tools/ve_combo.py tu tao: gio tung khung cua 9 don chem va 3 the mua chieu.
## Thu tu: ngang 1-2-3, xuong 1-2-3, len 1-2-3, roi chieu, hat tung, dam (moi loai ngang/xuong/len).
## vet = khung co vet chem; trung = khung trung dich (chieu: luc quat xuong).
## Ban ve tay (09/12/2026): gong = 2 khung khi gong; vao_gong / vao_phan = khung bat dau khi nha gong / phan cong.

const COT := 12
const HANG := 20
const HANG_VET := 18
const HANG_NGA := 18  # trung don, trung don, quy, nam
const HANG_LUOT := 19  # 4 khung moi huong: ngang, xuong, len

const DON := [
	{gio = [0.06, 0.05, 0.05, 0.05, 0.05, 0.09, 0.06, 0.06], vet = [false, false, true, true, true, true, true, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.06, 0.04, 0.05, 0.05, 0.05, 0.09, 0.06, 0.06], vet = [false, false, true, true, true, true, true, false], truoc = false, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.07, 0.05, 0.05, 0.05, 0.03, 0.03, 0.05, 0.06, 0.12], vet = [false, false, false, false, true, true, true, true, true], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.06, 0.05, 0.04, 0.04, 0.05, 0.09, 0.06, 0.06], vet = [false, false, true, true, true, true, true, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.06, 0.04, 0.04, 0.04, 0.05, 0.09, 0.06, 0.06], vet = [false, false, true, true, true, true, true, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.07, 0.05, 0.05, 0.05, 0.03, 0.03, 0.05, 0.06, 0.12], vet = [false, false, false, false, true, true, true, true, true], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.06, 0.05, 0.04, 0.04, 0.05, 0.09, 0.06, 0.06], vet = [false, false, true, true, true, true, true, false], truoc = false, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.06, 0.04, 0.04, 0.04, 0.05, 0.09, 0.06, 0.06], vet = [false, false, true, true, true, true, true, false], truoc = false, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.07, 0.05, 0.05, 0.05, 0.03, 0.03, 0.05, 0.06, 0.12], vet = [false, false, false, false, true, true, true, true, true], truoc = false, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.08, 0.08, 0.08, 0.08, 0.05, 0.05, 0.06, 0.1, 0.12], vet = [false, false, false, false, true, true, true, true, true], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.08, 0.08, 0.08, 0.08, 0.05, 0.05, 0.06, 0.1, 0.12], vet = [false, false, false, false, true, true, true, true, true], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.08, 0.08, 0.08, 0.08, 0.05, 0.05, 0.06, 0.1, 0.12], vet = [false, false, false, false, true, true, true, true, true], truoc = false, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.06, 0.035, 0.035, 0.035, 0.045, 0.06, 0.06, 0.07], vet = [false, false, true, true, true, true, true, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.06, 0.035, 0.035, 0.035, 0.045, 0.06, 0.06, 0.07], vet = [false, false, true, true, true, true, true, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.06, 0.035, 0.035, 0.035, 0.045, 0.06, 0.06, 0.07], vet = [false, false, true, true, true, true, true, false], truoc = false, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.09, 0.09, 0.12], vet = [false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.09, 0.09, 0.12], vet = [false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.09, 0.09, 0.12], vet = [false, false, false, false], truoc = false, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
]
