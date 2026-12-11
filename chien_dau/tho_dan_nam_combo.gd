extends RefCounted
## Do tools/nhan_vat_pixellab.py tu tao cho "tho_dan_nam". Cung thu tu hang voi combo.gd.

const COT := 16
const HANG := 20
const HANG_VET := 18
const HANG_NGA := 18
const HANG_LUOT := 19
const CHI_NGANG := false
const BAN_XA := true
const DAN := "nam"
const KHI := "tho_khi"
const ROI := "tho"
const CHIEU := "thien_am"
const MAU := Color(1.4, 1.0, 0.45)

const DON := [
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105], vet = [false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105], vet = [false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105], vet = [false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09], vet = [false, false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 9, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 9, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 8, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105], vet = [false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105], vet = [false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
]
