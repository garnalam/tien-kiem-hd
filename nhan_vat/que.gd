extends RefCounted
## Quê của 20 nhân vật: nơi vào game và nơi "hồi sinh tại nơi sinh ra". Theo truyện trong docs/truyen_nhan_vat/vung_*.md.
## Quê chưa có bản đồ thì tạm đặt ở bản đồ gần nhất (ghi "tạm"); có bản đồ rồi thì chỉ sửa dòng của người đó.
## [bản đồ, chỗ]: tên cổng = đứng trước cổng ấy; Vector3 = đứng đúng chỗ ấy; "" = chỗ vào sẵn của bản đồ.

const QUE := {
	# Kim
	"kim_kiem_nam": ["res://canh/kim/kiem_trung_chan_nui/kiem_trung_chan_nui.tscn", Vector3(-3, 0, -8.0)],   # Thẩm Dạ: Kiếm Trủng, sân trước nhà
	"kim_kiem": ["res://canh/kim/vo_duong/vo_duong.tscn", ""],                      # Yến Sương: đệ tử Cố Thanh Loan từ năm sáu tuổi
	"kim_giao": ["res://canh/kim/doanh_trai/doanh_trai.tscn", Vector3(0, 0, 13)],   # Hàn Liệt: Doanh Trại Thiên Cương Môn, giữa sân
	"kim_giao_nu": ["res://canh/kim/tuyet_linh/tuyet_linh.tscn", Vector3(4, 0, -20)],   # Bạch Nhạn: trạm gác trên đỉnh Tuyết Lĩnh
	# Mộc
	"moc_cung": ["res://canh/moc/rung_truc_xanh/rung_truc_xanh.tscn", Vector3(25, 0, -14)],   # Lâm Vọng: Truy Phong Trại (tạm: trường bắn trong rừng trúc; Thụ Ốc đang là cảnh sau cháy rừng)
	"moc_cung_nu": ["res://canh/moc/vach_day_leo/vach_day_leo.tscn", Vector3(-5, 0, -1)],   # Thanh Nha: Vách Dây Leo, dưới nhà cô trên gờ đá
	"moc_gay_nam": ["res://canh/moc/thung_lung_hoa/thung_lung_hoa.tscn", Vector3(18, 0, -4)],   # Kha Trì: Bách Thảo Cốc, sân tập
	"moc_gay": ["res://canh/moc/thung_lung_hoa/thung_lung_hoa.tscn", Vector3(17, 0, -10.3)],   # Đỗ Linh Chi: Bách Thảo Cốc, trước nhà chữa bệnh
	# Thủy
	"thuy_truong": ["res://canh/thuy/van_thuy_cung/van_thuy_cung.tscn", ""],        # Giang Trạm: Trầm Uyên nuôi trong cung từ năm năm tuổi
	"thuy_truong_nu": ["res://canh/thuy/bai_san_ho/bai_san_ho.tscn", Vector3(26, 0, 0)],   # Nguyệt Triều: truyện chỉ ghi lớn lên bên biển; đứng bên nước còn trong
	"thuy_quat_nam": ["res://canh/thuy/ben_cang/ben_cang.tscn", ""],                # Tạ Lãng: sống trên thuyền
	"thuy_quat": ["res://canh/thuy/van_dao/van_dao.tscn", ""],                      # Lam Tuyền: Vân Đảo
	# Hỏa
	"hoa_dai_dao": ["res://canh/hoa/dau_truong/dau_truong.tscn", ""],               # Chu Dã: Đấu Trường
	"hoa_dai_dao_nu": ["res://canh/hoa/phuong_hoang_son/phuong_hoang_son.tscn", ""],# Đan Hà: Phượng Hoàng Sơn
	"hoa_tieu4_nam": ["res://canh/hoa/xich_viem_giao/xich_viem_giao.tscn", ""],     # Dạ Ảnh: Xích Viêm Giáo
	"hoa_tieu4": ["res://canh/hoa/cho_sa_mac/cho_sa_mac.tscn", ""],                 # Nhật Sa: theo đoàn buôn qua Hoàng Sa
	# Thổ
	"tho_riu": ["res://canh/tho/thach_son_phai/thach_son_phai.tscn", ""],           # Nghiêm Thạch: Thạch Sơn Phái
	"tho_riu_nu": ["res://canh/tho/dong_co/dong_co.tscn", ""],                      # Kiều Mãn: Đồng Cỏ Chăn Thả
	"tho_dan_nam": ["res://canh/tho/cao_nguyen_gio/cao_nguyen_gio.tscn", ""],       # Cao Tịch: Cao Nguyên Gió
	"tho_dan_nu": ["res://canh/tho/cho_gom/cho_gom.tscn", ""],                      # Phù Dao: Chợ Gốm
}


static func cua(bo: String) -> Array:
	return QUE.get(bo, QUE.kim_giao)


## Chỗ đứng ở quê; nhân vật `nv` phải đang ở đúng bản đồ quê. cho_dau là chỗ đặt sẵn nhân vật trong bản đồ.
static func cho_dung(nv: Node3D, bo: String) -> Vector3:
	var o: Variant = cua(bo)[1]
	if o is Vector3:
		return Vector3(o.x, MatCao.cao_tai(o.x, o.z), o.z)
	var g := nv.get_parent().get_node_or_null("Cong/" + str(o)) as Node3D if str(o) != "" else null
	if g == null:
		return nv.cho_dau
	var p: Vector3 = g.global_position + g.vao
	return Vector3(p.x, nv.cho_dau.y, p.z)
