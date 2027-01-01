extends RefCounted
## Bộ 5 chiêu phím 1-5 mà từng nhân vật ĐANG DÙNG. Chiêu nằm ở hai kho: kho_chieu_cu.gd (100 chiêu đã làm, cất để dùng lại)
## và kho_chieu_moi.gd (nam nữ cùng phái chung chiêu). Muốn đổi một phái thì sửa DUNG, chỗ khác trong game không phải sửa gì.
## Chạy với biến môi trường CHIEU=cu (hoặc moi) thì mọi phái dùng kho đó: để thử chiêu cũ xem còn chạy tốt không.

const CU := preload("res://chien_dau/kho_chieu_cu.gd")
const MOI := preload("res://chien_dau/kho_chieu_moi.gd")

const PHAI := {
	"kiem": ["kim_kiem_nam", "kim_kiem"], "giao": ["kim_giao", "kim_giao_nu"],
	"cung": ["moc_cung", "moc_cung_nu"], "gay": ["moc_gay_nam", "moc_gay"],
	"truong": ["thuy_truong", "thuy_truong_nu"], "quat": ["thuy_quat_nam", "thuy_quat"],
	"dao": ["hoa_dai_dao", "hoa_dai_dao_nu"], "tieu": ["hoa_tieu4_nam", "hoa_tieu4"],
	"riu": ["tho_riu", "tho_riu_nu"], "dan": ["tho_dan_nam", "tho_dan_nu"],
}
## "cu" / "moi" cho từng phái. Để "moi" mà kho mới chưa có phái đó thì vẫn dùng chiêu cũ.
const DUNG := {
	"kiem": "moi", "giao": "moi", "cung": "moi", "gay": "moi", "truong": "moi",
	"quat": "moi", "dao": "moi", "tieu": "moi", "riu": "moi", "dan": "moi",
}

static var BO: Dictionary = _ghep()


static func _ghep() -> Dictionary:
	var ep := OS.get_environment("CHIEU")
	var ra := {}
	for phai: String in PHAI:
		var kho: String = ep if ep in ["cu", "moi"] else DUNG[phai]
		for bo: String in PHAI[phai]:
			ra[bo] = MOI.BO[bo] if kho == "moi" and MOI.BO.has(bo) else CU.BO[bo]
	return ra


## Nhân vật này đang dùng bộ chiêu mới (nhiệm vụ, cây kỹ năng hỏi để đổi lời nhắc cho đúng chiêu).
static func la_moi(bo_hinh: String) -> bool:
	return MOI.BO.has(bo_hinh) and BO[bo_hinh] == MOI.BO[bo_hinh]


static func chieu(bo_hinh: String) -> Array:
	return BO[bo_hinh].chieu if BO.has(bo_hinh) else []
