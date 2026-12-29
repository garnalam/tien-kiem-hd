extends SceneTree
# Mở game THẬT (có cửa sổ, hỏi user trước) để xem chiêu của một nhân vật: NV=hoa_dai_dao_nu. Quảng trường, có 5 con quái quanh người, nội lực luôn đầy, chiêu hồi trong 1 giây.
# Phím G: mất hết máu ngay (để xem Niết Bàn). THU=1: chạy thử không cửa sổ rồi tự thoát.
var BO_NV := OS.get_environment("NV") if OS.get_environment("NV") != "" else "hoa_dai_dao_nu"
var nv: Node
var t := 0
var g_cu := false
func _initialize() -> void: change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func _physics_process(_d: float) -> bool:
	if current_scene == null: return false
	var moi := current_scene.get_node_or_null("NhanVat")
	if moi == null or moi.get("tran") == null: return false
	if moi != nv: nv = moi; t = 0
	t += 1
	if t == 2:
		root.get_node("ChuyenCanh").bo_hinh = BO_NV
		if nv.bo_hinh != BO_NV: nv._nap_hinh(BO_NV)
	if t == 6 and current_scene.name == "QuangTruong":
		for k in 5: nv.tran._tha(["coc", "ma", "khi"][k % 3], nv.position + [Vector3(-3.5, 0, 0), Vector3(-5, 0, 1.2), Vector3(4, 0, 0.8), Vector3(0.5, 0, 4), Vector3(5.5, 0, -1)][k])
	if t == 150 and OS.get_environment("CHUP") != "": root.get_texture().get_image().save_png(OS.get_environment("CHUP"))      # chụp cửa sổ một lần để kiểm
	nv.noi_luc = nv.noi_luc_toi_da
	if nv.hoi_kn.has(nv.bo_hinh):
		for k in 5: nv.hoi_kn[nv.bo_hinh][k] = minf(nv.hoi_kn[nv.bo_hinh][k], 1.0)
	var g := Input.is_physical_key_pressed(KEY_G)
	if g and not g_cu: nv.bat_tu = 0.0; nv.nhay = 0.0; nv.trung_don(9999.0, Vector3(1, 0, 0))
	g_cu = g
	if OS.get_environment("THU") == "1" and t == 120: print("đạt: ", nv.bo_hinh, " quái ", get_nodes_in_group("quai").size()); return true
	return false
