extends RefCounted
## Do tools/nhan_vat_pixellab.py tu tao (hang 0-19: tools/don_ghep.py) cho "tho_riu_nu". Cung thu tu hang voi combo.gd.

const COT := 20
const HANG := 20
const HANG_VET := 18
const HANG_NGA := 18
const HANG_LUOT := 19
const CHI_NGANG := false
const KHI := "tho_khi"
const ROI := "tho"
const CHIEU := "khai_son"
const MAU := Color(1.4, 1.0, 0.45)

const DON := [
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 6, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 8, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 8, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 6, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 6, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.04, 0.04, 0.04, 0.04, 0.04, 0.04, 0.04, 0.04, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 9, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 6, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 6, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 6, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
]
