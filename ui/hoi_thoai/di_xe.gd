extends RefCounted
## Đi xe, đi đò giữa Kinh Thành và năm vùng (chưa có đường đi bộ nối nhau). Người trong BEN có thêm một câu khi nói chuyện.
## Kinh Thành ở giữa: từ vùng này sang vùng kia thì về Kinh Thành rồi đi tiếp. Chưa lấy tiền (game chưa có bạc thật).

const TRAM := "res://canh/trung_chau/dich_tram/dich_tram.tscn"
## Vùng (tên thư mục trong canh/) -> nơi xe dừng: [tên trên vé, bản đồ, cổng đứng cạnh, lời lúc bán vé]
const NOI := {
	"trung_chau": ["Kinh Thành", TRAM, "Bac", ""],
	"kim": ["Bạch Ngọc thành", "res://canh/kim/dai_tuyen_nguoi/dai_tuyen_nguoi.tscn", "Nam", "Trên ấy đang tuyết, trùm thêm cái áo vào nhé."],
	"moc": ["Thanh Lâm thành", "res://canh/moc/cong_chinh/cong_chinh.tscn", "Dong", "Đường rừng xóc lắm, ngồi cho chắc nhé."],
	"thuy": ["Thủy Đô", "res://canh/thuy/dai_tuyen_thuy/dai_tuyen_thuy.tscn", "Tay", "Xe ra tới bến thì sang đò. Ai say sóng nhớ ngậm lát gừng."],
	"hoa": ["Xích Thành", "res://canh/hoa/pho_da_do/pho_da_do.tscn", "Tay", "Nhớ mang nước theo, đường ấy toàn cát."],
	"tho": ["Trường Thành Nam", "res://canh/tho/dai_tuyen_tho/dai_tuyen_tho.tscn", "Nam", "Xe leo dốc hơi lâu, khách chịu khó nhé."],
}
## Bản đồ -> người chở. Cô Bán Vé bán vé mọi vùng; người ở các vùng chỉ chở về Kinh Thành.
const BEN := {
	"res://canh/trung_chau/dich_tram/dich_tram.tscn": {"BanVe": {"ten": "Cô Bán Vé", "cau": "Mua vé đi vùng khác."}},
	"res://canh/kim/dai_tuyen_nguoi/dai_tuyen_nguoi.tscn": {"GacNam1": {"ten": "Lính Gác Cổng Nam", "cau": "Cho đi nhờ về Kinh Thành.", "loi": "Xe về Kinh Thành đang đợi ngoài cổng. Lên đi, kẻo tuyết lấp đường."}},
	"res://canh/moc/cong_chinh/cong_chinh.tscn": {"LinhGacTrai": {"ten": "Lính Gác Cổng", "cau": "Có xe về Kinh Thành không?", "loi": "Có, xe chở thuốc sắp chạy. Đường ra ải đang sửa, họ đi vòng lối trong rừng."}},
	"res://canh/thuy/dai_tuyen_thuy/dai_tuyen_thuy.tscn": {"LaiDoCung": {"ten": "Người Lái Đò", "cau": "Đò có về Kinh Thành không?", "loi": "Có chứ. Xuôi sông tới bến rồi lên xe đi tiếp. Khách bước xuống, khẽ thôi kẻo chòng chành."}},
	"res://canh/hoa/pho_da_do/pho_da_do.tscn": {"NguoiLacDa": {"ten": "Người Dắt Lạc Đà", "cau": "Đi nhờ lạc đà về Kinh Thành.", "loi": "Được, nó nghỉ đủ rồi. Trèo lên, bám cho chắc, lúc nó đứng dậy hay xô về trước."}},
	"res://canh/tho/dai_tuyen_tho/dai_tuyen_tho.tscn": {"LinhCongNam": {"ten": "Lính Gác Đường", "cau": "Có xe về Kinh Thành không?", "loi": "Xe chở kê sắp xuống núi, còn một chỗ. Ngồi lên bao mà đi."}},
}


static func _canh(npc: Node) -> String:
	var c := npc.get_tree().current_scene
	return c.scene_file_path if c else ""


static func _ben(npc: Node) -> Dictionary:
	return BEN.get(_canh(npc), {}).get(String(npc.name), {})


static func vung_cua(canh: String) -> String:
	return canh.get_slice("/", 3)


## Người này có chở mình đi đúng hướng tới vùng `vung` không.
static func cho_toi(npc: Node, vung: String) -> bool:
	return not _ben(npc).is_empty() and vung != vung_cua(_canh(npc)) and NOI.has(vung)


## Đang ở `canh`, cần tới vùng `vung`: một dòng ngắn chỉ chỗ đi xe; "" = cùng vùng, hoặc vùng chưa có xe.
static func huong_dan(canh: String, vung: String) -> String:
	var day := vung_cua(canh)
	if day == vung or not NOI.has(vung) or not NOI.has(day):
		return ""
	if BEN.has(canh):
		return "Đi xe: " + BEN[canh].values()[0].ten
	return "Đi xe ở " + load("res://ui/hud/hud.gd").TEN_BAN_DO.get(str(NOI[day][1]).get_file().get_basename(), "")


static func loi(npc: Node, goc: Dictionary) -> Dictionary:
	var b := _ben(npc)
	if b.is_empty():
		return goc
	var dl := goc.duplicate(true)
	dl.goc.chon.insert(maxi(dl.goc.chon.size() - 1, 0), ["tui_tien", b.cau, "xe:hoi"])      # trước câu tạm biệt
	while dl.goc.chon.size() > 4:
		dl.goc.chon.remove_at(dl.goc.chon.size() - 3)
	dl.ten = b.ten
	return dl


static func doan(k: String, npc: Node) -> Dictionary:
	var b := _ben(npc)
	if b.is_empty():
		return {}
	if k == "hoi":
		return _len_xe(b.loi, "trung_chau") if b.has("loi") else _ban_ve(["kim", "moc", "thuy"], ["noi_chuyen", "Còn nơi nào nữa?", "xe:nua"])
	if k == "nua":
		return _ban_ve(["hoa", "tho"], ["noi_chuyen", "Xem lại mấy nơi kia.", "xe:hoi"])
	if k.begins_with("ve_"):
		return _len_xe("Xe đi %s sắp chạy đây! %s" % [NOI[k.substr(3)][0], NOI[k.substr(3)][3]], k.substr(3))
	if k.begins_with("di_"):
		var n: Array = NOI[k.substr(3)]
		npc.get_node("/root/ChuyenCanh").di_toi(n[1], n[2])
	return {}


static func _ban_ve(vung: Array, cuoi: Array) -> Dictionary:
	var chon := vung.map(func(v: String) -> Array: return ["tui_tien", NOI[v][0], "xe:ve_" + v])
	chon.append(cuoi)
	return {"loi": ["Khách muốn đi đâu? Hôm nay nhà xe không lấy tiền."], "chon": chon}


static func _len_xe(cau: String, vung: String) -> Dictionary:
	return {"loi": [cau], "chon": [["tam_biet", "Lên đường.", "xe:di_" + vung], ["tam_biet", "Để lần sau.", ""]]}
