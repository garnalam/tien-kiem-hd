extends RefCounted
## Do tools/ghep_rnu_giap.py tự tạo: bộ đòn rìu nữ lúc đang mặc Kim Ngưu Giáp. Cùng thứ tự hàng với combo.gd; vệt rìu sừng trâu in sẵn trong khung.

const COT := 20
const HANG := 20
const O_LECH := 31
const HANG_VET := 18
const HANG_NGA := 18
const HANG_LUOT := 19
const CHI_NGANG := false
const KHI := "tho_khi"
const ROI := "tho"
const CHIEU := "khai_son"
const MAU := Color(1.4, 1.0, 0.45)

const DON := [
	{gio = [0.04, 0.04, 0.06, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.08, 0.07, 0.07, 0.06, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.035, 0.035, 0.05, 0.05, 0.03, 0.03, 0.03, 0.04, 0.03, 0.03, 0.025, 0.025, 0.05, 0.06, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 6, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.05, 0.09, 0.03, 0.03, 0.03, 0.04, 0.03, 0.03, 0.04, 0.04, 0.1, 0.09, 0.07, 0.06, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.05, 0.07, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.08, 0.07, 0.07, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.035, 0.035, 0.05, 0.06, 0.03, 0.03, 0.04, 0.035, 0.035, 0.025, 0.025, 0.07, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.05, 0.09, 0.03, 0.03, 0.04, 0.03, 0.03, 0.04, 0.04, 0.1, 0.09, 0.07, 0.06, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.05, 0.06, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.07, 0.07, 0.07, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.035, 0.035, 0.05, 0.06, 0.03, 0.03, 0.04, 0.035, 0.035, 0.03, 0.03, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.05, 0.05, 0.05, 0.03, 0.03, 0.03, 0.04, 0.03, 0.03, 0.04, 0.04, 0.1, 0.09, 0.07, 0.06, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 6, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.04, 0.05, 0.07, 0.04, 0.03, 0.03, 0.05, 0.04, 0.04, 0.045, 0.045, 0.09, 0.08, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 6, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.05, 0.07, 0.07, 0.03, 0.03, 0.05, 0.04, 0.04, 0.045, 0.045, 0.09, 0.08, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.04, 0.07, 0.07, 0.03, 0.03, 0.05, 0.04, 0.04, 0.045, 0.045, 0.09, 0.08, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 5, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.05, 0.03, 0.03, 0.03, 0.04, 0.03, 0.03, 0.025, 0.025, 0.05, 0.06, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.035, 0.05, 0.06, 0.03, 0.03, 0.04, 0.035, 0.035, 0.025, 0.025, 0.07, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.035, 0.05, 0.06, 0.03, 0.03, 0.04, 0.035, 0.035, 0.03, 0.03, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.09, 0.03, 0.03, 0.03, 0.04, 0.03, 0.03, 0.04, 0.04, 0.1, 0.09, 0.07, 0.06, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.09, 0.03, 0.03, 0.04, 0.03, 0.03, 0.04, 0.04, 0.1, 0.09, 0.07, 0.06, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.05, 0.03, 0.03, 0.03, 0.04, 0.03, 0.03, 0.04, 0.04, 0.1, 0.09, 0.07, 0.06, 0.06, 0.06, 0.08], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 3, gong = [0, 1], vao_gong = 1, vao_phan = 0},
]
