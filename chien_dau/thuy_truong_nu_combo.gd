extends RefCounted
## Do tools/nhan_vat_pixellab.py tu tao cho "thuy_truong_nu". Cung thu tu hang voi combo.gd.

const COT := 16
const HANG := 20
const HANG_VET := 18
const HANG_NGA := 18
const HANG_LUOT := 19
const CHI_NGANG := false
const KHI := "thuy_khi"
const ROI := "thuy"
const CHIEU := "thuy_lao"
const PHEP_JJ := true
const BAN_XA := true   # J tầm xa hết: đứng yên bắn cầu nước / cột nước / rồng nước, không có đòn cận chiến
const MAU := Color(0.45, 0.85, 1.3)

const DON := [
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 6, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 2, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09], vet = [false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 8, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09], vet = [false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09], vet = [false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 6, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 10, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 8, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 8, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 1, gong = [0, 1], vao_gong = 0, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09], vet = [false, false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false], truoc = true, trung = 1, gong = [0, 1], vao_gong = 0, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09], vet = [false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
]
