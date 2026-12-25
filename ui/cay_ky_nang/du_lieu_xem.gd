extends RefCounted
## Do tools/dua_xem_chieu.py tu tao. Doan quay that 5 chieu (nguoi + hieu ung, 30 hinh/giay) trong xem/<bo_hinh>_<so>.png:
## n = so khung, cot = so khung moi hang, w x h = co khung (da vua khung xem), x, y = cho chan luc dau trong khung.

const HINH_GIAY := 30.0

const XEM := {
	"kim_kiem": [{n = 58, cot = 15, w = 269, h = 122, x = 39, y = 110}, {n = 71, cot = 23, w = 178, h = 129, x = 73, y = 84}, {n = 55, cot = 15, w = 269, h = 122, x = 94, y = 97}, {n = 71, cot = 15, w = 269, h = 121, x = 38, y = 88}, {n = 79, cot = 18, w = 224, h = 129, x = 53, y = 101}],
	"kim_kiem_nam": [{n = 58, cot = 15, w = 269, h = 67, x = 74, y = 54}, {n = 67, cot = 15, w = 269, h = 121, x = 44, y = 93}, {n = 59, cot = 15, w = 269, h = 127, x = 58, y = 87}, {n = 67, cot = 15, w = 269, h = 118, x = 42, y = 87}, {n = 79, cot = 23, w = 176, h = 129, x = 28, y = 94}],
}
