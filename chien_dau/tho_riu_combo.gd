extends RefCounted
## Do tools/nhan_vat_pixellab.py tu tao (hang 0-19: tools/don_ghep.py) cho "tho_riu". Cung thu tu hang voi combo.gd.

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
# Đòn nối liền: [trái, xuống, lên]; J để rìu sau hông -> JJ xoay ngay từ khung 4 -> JJJ vút lên từ khung 3
const VAO_NHANH := [[], [4, 4, 4], [3, 3, 3]]
const VAO_MUON := [[], [1, 1, 1], [1, 1, 1]]
const MAU := Color(1.4, 1.0, 0.45)

const DON := [
	{gio = [0.04, 0.04, 0.04, 0.04, 0.055, 0.03, 0.03, 0.06, 0.05, 0.06, 0.07, 0.07, 0.06, 0.06, 0.06, 0.06, 0.07], vet = [false, false, false, false, false, true, true, true, true, true, false, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.035, 0.035, 0.035, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.06, 0.05, 0.06, 0.07, 0.07, 0.06, 0.06, 0.06, 0.07], vet = [false, false, false, false, true, true, true, true, true, true, true, true, true, true, false, false, false, false, false, false], truoc = true, trung = 11, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.035, 0.035, 0.035, 0.035, 0.035, 0.035, 0.06, 0.03, 0.03, 0.03, 0.08, 0.08, 0.08, 0.08, 0.06, 0.06, 0.06, 0.06, 0.07], vet = [false, false, false, false, true, true, true, true, true, true, true, true, true, false, false, false, false, false, false, false], truoc = true, trung = 11, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.04, 0.04, 0.04, 0.055, 0.03, 0.03, 0.06, 0.05, 0.06, 0.07, 0.07, 0.06, 0.06, 0.06, 0.06, 0.07], vet = [false, false, false, false, false, true, true, true, true, true, false, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.035, 0.035, 0.035, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.06, 0.05, 0.06, 0.07, 0.07, 0.06, 0.06, 0.06, 0.07], vet = [false, false, false, false, true, true, true, true, true, true, true, true, true, true, false, false, false, false, false, false], truoc = true, trung = 11, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.035, 0.035, 0.035, 0.035, 0.035, 0.035, 0.06, 0.03, 0.03, 0.03, 0.08, 0.08, 0.08, 0.08, 0.06, 0.06, 0.06, 0.06, 0.07], vet = [false, false, false, false, true, true, true, true, true, true, true, true, true, false, false, false, false, false, false, false], truoc = true, trung = 11, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.04, 0.04, 0.04, 0.055, 0.03, 0.03, 0.06, 0.05, 0.06, 0.07, 0.07, 0.06, 0.06, 0.06, 0.06, 0.07], vet = [false, false, false, false, false, true, true, true, true, true, false, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.035, 0.035, 0.035, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.06, 0.05, 0.06, 0.07, 0.07, 0.06, 0.06, 0.06, 0.07], vet = [false, false, false, false, true, true, true, true, true, true, true, true, true, true, false, false, false, false, false, false], truoc = true, trung = 11, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.035, 0.035, 0.035, 0.035, 0.035, 0.035, 0.06, 0.03, 0.03, 0.03, 0.08, 0.08, 0.08, 0.08, 0.06, 0.06, 0.06, 0.06, 0.07], vet = [false, false, false, false, true, true, true, true, true, true, true, true, true, false, false, false, false, false, false, false], truoc = true, trung = 11, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 10, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.036, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 10, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.033, 0.033, 0.033, 0.033, 0.033, 0.033, 0.033, 0.033, 0.033, 0.033, 0.033, 0.05, 0.06, 0.075, 0.09, 0.105, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false], truoc = true, trung = 11, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.06, 0.05, 0.06, 0.07, 0.07, 0.06, 0.06, 0.06, 0.07], vet = [true, true, true, true, true, true, true, true, true, true, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.06, 0.05, 0.06, 0.07, 0.07, 0.06, 0.06, 0.06, 0.07], vet = [true, true, true, true, true, true, true, true, true, true, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.06, 0.05, 0.06, 0.07, 0.07, 0.06, 0.06, 0.06, 0.07], vet = [true, true, true, true, true, true, true, true, true, true, false, false, false, false, false, false], truoc = true, trung = 7, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.055, 0.03, 0.03, 0.06, 0.05, 0.06, 0.07, 0.07, 0.06, 0.06, 0.06], vet = [false, false, true, true, true, true, true, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.055, 0.03, 0.03, 0.06, 0.05, 0.06, 0.07, 0.07, 0.06, 0.06, 0.06], vet = [false, false, true, true, true, true, true, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
	{gio = [0.04, 0.055, 0.03, 0.03, 0.06, 0.05, 0.06, 0.07, 0.07, 0.06, 0.06, 0.06], vet = [false, false, true, true, true, true, true, false, false, false, false, false], truoc = true, trung = 4, gong = [0, 1], vao_gong = 1, vao_phan = 0},
]
