extends RefCounted
## Do tools/nhan_vat_kho.py tu tao cho "nu_024" (khung goc tkvt_00_024). Cung thu tu hang voi combo.gd.

const COT := 12
const HANG := 20
const HANG_VET := 18
const HANG_NGA := 18
const HANG_LUOT := 19
const CHI_NGANG := true

const DON := [
	{gio = [0.05, 0.05, 0.05, 0.06, 0.06, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.05, 0.06, 0.07, 0.07, 0.06, 0.08], vet = [false, false, false, false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.05, 0.05, 0.07, 0.07, 0.08, 0.08, 0.1], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.05, 0.05, 0.06, 0.06, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.05, 0.06, 0.07, 0.07, 0.06, 0.08], vet = [false, false, false, false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.05, 0.05, 0.07, 0.07, 0.08, 0.08, 0.1], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.05, 0.05, 0.06, 0.06, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.05, 0.06, 0.07, 0.07, 0.06, 0.08], vet = [false, false, false, false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.05, 0.05, 0.07, 0.07, 0.08, 0.08, 0.1], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.07, 0.07, 0.07, 0.09, 0.06, 0.07, 0.08, 0.14], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.07, 0.07, 0.07, 0.09, 0.06, 0.07, 0.08, 0.14], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.07, 0.07, 0.07, 0.09, 0.06, 0.07, 0.08, 0.14], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.05, 0.06, 0.06, 0.07, 0.1], vet = [false, false, false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.05, 0.06, 0.06, 0.07, 0.1], vet = [false, false, false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.05, 0.06, 0.06, 0.07, 0.1], vet = [false, false, false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.09, 0.09, 0.12], vet = [false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.09, 0.09, 0.12], vet = [false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.09, 0.09, 0.12], vet = [false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
]
