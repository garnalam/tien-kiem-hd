extends RefCounted
## Do tools/nhan_vat_pixellab.py tu tao (hang 0-19: tools/don_ghep.py) cho "thuy_quat". Cung thu tu hang voi combo.gd.

const COT := 20
const HANG := 20
const O_LECH := 37
const HANG_VET := 18
const HANG_NGA := 18
const HANG_LUOT := 19
const CHI_NGANG := false
const KHI := "thuy_khi"
const ROI := "thuy"
const CHIEU := "bang_phong"
const QUET_VONG := 3.6       # JJ: vành nước quét quanh người, trúng cả quái sau lưng trong bán kính này (m)
const SEN := true            # JJJ: áp quạt xuống đất, sen nước nở dưới chân quái (chien_dau.gd sen_nuoc)
# Đòn nối liền: [trái, xuống, lên] (xem thuy_truong_combo.gd)
const VAO_NHANH := [[], [1, 1, 1], [1, 1, 1]]
const VAO_MUON := [[], [1, 1, 1], [1, 1, 1]]
const MAU := Color(0.45, 0.85, 1.3)

const DON := [
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 6, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 8, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 10, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 6, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 8, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 10, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 6, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 8, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 10, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.045, 0.045, 0.045, 0.045, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
]
