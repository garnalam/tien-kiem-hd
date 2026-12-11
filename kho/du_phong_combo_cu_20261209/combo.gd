extends RefCounted
## Do tools/ve_combo.py tu tao: gio tung khung cua 9 don chem va 3 the mua chieu.
## Thu tu: ngang 1-2-3, xuong 1-2-3, len 1-2-3, roi chieu, hat tung, dam (moi loai ngang/xuong/len).
## vet = khung co vet chem; trung = khung trung dich (chieu: luc quat xuong).

const COT := 23
const HANG := 20
const HANG_VET := 18
const HANG_NGA := 18  # trung don, trung don, quy, nam
const HANG_LUOT := 19  # 4 khung moi huong: ngang, xuong, len

const DON := [
	{gio = [0.019, 0.019, 0.015, 0.015, 0.015, 0.022, 0.015, 0.015, 0.02, 0.02, 0.02, 0.02, 0.025, 0.025, 0.08], vet = [false, false, false, false, false, false, true, true, true, true, true, true, true, true, true], truoc = true, trung = 8},
	{gio = [0.0167, 0.0167, 0.0167, 0.015, 0.015, 0.015, 0.015, 0.02, 0.02, 0.02, 0.02, 0.0167, 0.0167, 0.0167, 0.08], vet = [false, false, false, false, false, true, true, true, true, true, true, true, true, true, true], truoc = false, trung = 7},
	{gio = [0.0233, 0.0233, 0.0233, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.015, 0.015, 0.015, 0.015, 0.025, 0.025, 0.03, 0.03, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, true, true, true, true, true, true, true, true, true], truoc = true, trung = 14},
	{gio = [0.019, 0.019, 0.015, 0.015, 0.015, 0.022, 0.015, 0.015, 0.02, 0.02, 0.02, 0.02, 0.0167, 0.0167, 0.0167, 0.08], vet = [false, false, false, false, false, false, true, true, true, true, true, true, true, true, true, true], truoc = true, trung = 8},
	{gio = [0.0167, 0.0167, 0.0167, 0.015, 0.015, 0.015, 0.015, 0.02, 0.02, 0.02, 0.02, 0.0167, 0.0167, 0.0167, 0.08], vet = [false, false, false, false, false, true, true, true, true, true, true, true, true, true, true], truoc = true, trung = 7},
	{gio = [0.0233, 0.0233, 0.0233, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.015, 0.015, 0.015, 0.015, 0.025, 0.025, 0.03, 0.03, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, true, true, true, true, true, true, true, true, true], truoc = true, trung = 14},
	{gio = [0.019, 0.019, 0.015, 0.015, 0.015, 0.022, 0.015, 0.015, 0.02, 0.02, 0.02, 0.02, 0.025, 0.025, 0.08], vet = [false, false, false, false, false, false, true, true, true, true, true, true, true, true, true], truoc = false, trung = 8},
	{gio = [0.0167, 0.0167, 0.0167, 0.015, 0.015, 0.015, 0.015, 0.02, 0.02, 0.02, 0.02, 0.0167, 0.0167, 0.0167, 0.08], vet = [false, false, false, false, false, true, true, true, true, true, true, true, true, true, true], truoc = false, trung = 7},
	{gio = [0.0233, 0.0233, 0.0233, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.015, 0.015, 0.015, 0.015, 0.025, 0.025, 0.03, 0.03, 0.12], vet = [false, false, false, false, false, false, false, false, false, false, false, false, true, true, true, true, true, true, true, true, true], truoc = false, trung = 14},
	{gio = [0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02, 0.035, 0.035, 0.0333, 0.0333, 0.0333, 0.0167, 0.0167, 0.0167, 0.05, 0.05, 0.12], vet = [false, false, false, true, true, true, true, true, true, true, true, true, true, true, true, true, true, false, false, false, false, false, false], truoc = false, trung = 19},
	{gio = [0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02, 0.035, 0.035, 0.0333, 0.0333, 0.0333, 0.0167, 0.0167, 0.0167, 0.05, 0.05, 0.12], vet = [false, false, false, true, true, true, true, true, true, true, true, true, true, true, true, true, true, false, false, false, false, false, false], truoc = false, trung = 19},
	{gio = [0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.0167, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02, 0.035, 0.035, 0.0333, 0.0333, 0.0333, 0.0167, 0.0167, 0.0167, 0.05, 0.05, 0.12], vet = [false, false, false, true, true, true, true, true, true, true, true, true, true, true, true, true, true, false, false, false, false, false, false], truoc = false, trung = 19},
	{gio = [0.02, 0.02, 0.02, 0.0175, 0.0175, 0.015, 0.015, 0.0175, 0.0175, 0.015, 0.015, 0.015, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02, 0.07], vet = [false, false, false, false, false, true, true, true, true, true, true, true, true, true, true, true, true, true, false], truoc = true, trung = 7},
	{gio = [0.02, 0.02, 0.02, 0.0175, 0.0175, 0.0175, 0.0175, 0.015, 0.015, 0.015, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02, 0.07], vet = [false, false, false, true, true, true, true, true, true, true, true, true, true, true, true, true, false], truoc = true, trung = 5},
	{gio = [0.02, 0.02, 0.02, 0.0175, 0.0175, 0.0175, 0.0175, 0.015, 0.015, 0.015, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02, 0.07], vet = [false, false, false, true, true, true, true, true, true, true, true, true, true, true, true, true, false], truoc = false, trung = 5},
	{gio = [0.025, 0.025, 0.045, 0.045, 0.03, 0.03, 0.03, 0.12], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 2},
	{gio = [0.025, 0.025, 0.045, 0.045, 0.03, 0.03, 0.03, 0.12], vet = [false, false, false, false, false, false, false, false], truoc = true, trung = 2},
	{gio = [0.025, 0.025, 0.045, 0.045, 0.045, 0.045, 0.12], vet = [false, false, false, false, false, false, false], truoc = false, trung = 2},
]
