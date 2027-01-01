extends SceneTree
# Chạy thử không cửa sổ mọi nhân vật x 3 hướng: bấm J nhịp người chơi -> J, JJ, JJJ; K; J-J-K; trúng đòn; chết. In hàng hình đã hiện.
const NV := ["kim_giao", "kim_giao_nu", "kim_kiem", "kim_kiem_nam", "moc_cung", "moc_cung_nu", "moc_gay", "moc_gay_nam",
	"thuy_truong", "thuy_truong_nu", "thuy_quat", "thuy_quat_nam", "hoa_dai_dao", "hoa_dai_dao_nu", "hoa_tieu4", "hoa_tieu4_nam",
	"tho_dan_nam", "tho_dan_nu", "tho_riu", "tho_riu_nu"]
const HUONG := ["trai", "xuong", "len"]
var t := 0
var i := int(OS.get_environment("TU"))      # chia phần chạy song song: TU = lượt đầu, DEN = lượt dừng (bỏ trống: cả 60 lượt)
var den := int(OS.get_environment("DEN")) if OS.get_environment("DEN") != "" else 60
var hang := {}
var bac := {}
var mac := OS.get_environment("MAC") != ""      # MAC=1: vừa đánh vừa mặc, tháo, đổi đồ lẫn bậc
var TB: GDScript = load("res://trang_bi/trang_bi.gd")
var tieu := {}
func phim(k: Key, bam: bool) -> void:
	var e := InputEventKey.new(); e.physical_keycode = k; e.keycode = k; e.pressed = bam
	Input.parse_input_event(e)
func _initialize() -> void:
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func _physics_process(_d: float) -> bool:
	var c := current_scene
	if c == null: return false
	var nv := c.get_node_or_null("NhanVat")
	if nv == null or nv.tran == null: return false
	t += 1
	var ten: String = NV[i / 3]
	if t == 5:
		nv._nap_hinh(ten); nv.huong = HUONG[i % 3]; nv.hoi_chieu = 0.0
		if mac: TB.mac(ten, "giap%d" % (i % 6 + 1)); TB.mac(ten, "mu%d" % ((i + 2) % 6 + 1)); TB.mac(ten, "vu_khi%d" % (i % 6 + 1)); nv.doi_do()
	if mac and t == 85: TB.thao(ten, "giap"); nv.doi_do()      # tháo giữa lúc đang ra đòn
	if mac and t == 210: TB.mac(ten, "giap%d" % ((i + 3) % 6 + 1)); TB.thao(ten, "mu"); TB.mac(ten, "vu_khi%d" % ((i + 3) % 6 + 1)); nv.doi_do()
	if mac and t > 5 and nv.hinh_danh.visible: bac[int(nv.vl_danh.get_shader_parameter("ao_bac"))] = true
	nv.noi_luc_toi_da = 999.0; nv.noi_luc = 999.0
	nv.mau = maxf(nv.mau, 500.0)
	for b in [20, 50, 80, 420, 450]:
		if t == b: phim(KEY_J, true)
		if t == b + 1: phim(KEY_J, false)
	for b in [200, 480]:
		if t == b: nv.hoi_chieu = 0.0; phim(KEY_K, true)
		if t == b + 1: phim(KEY_K, false)
	if t == 640: nv.bat_tu = 0.0; nv.trung_don(1.0, Vector3(1, 0, 0))
	if t > 5 and nv.hinh_danh.visible:
		hang[nv.hinh_danh.frame / nv.hinh_danh.hframes] = maxi(hang.get(nv.hinh_danh.frame / nv.hinh_danh.hframes, 0), nv.hinh_danh.frame % nv.hinh_danh.hframes)
	for n in nv.tran.get_children():
		if n.get_script() and n.get_script().resource_path.ends_with("tieu4_bay.gd"):
			tieu[n.hinh.texture.resource_path.get_file()] = true
	if t > 690:
		print("KQ ", ten, " ", HUONG[i % 3], " hang:cot ", hang, " ", tieu.keys(), " mau ao ", bac.keys())
		hang = {}; tieu = {}; bac = {}; t = 0; i += 1
		if i >= den: return true
	return false
