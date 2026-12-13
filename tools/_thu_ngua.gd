extends SceneTree
# thu cuoi ngua chay an: bam N len ngua, giu D phi sang phai, do toc do, sang ban do khac van con cuoi, bam J thi xuong
var t := 0
var nv: Node
var x0 := 0.0
func phim(k: Key, bam: bool) -> void:
	var e := InputEventKey.new(); e.physical_keycode = k; e.keycode = k; e.pressed = bam
	Input.parse_input_event(e)
func _initialize() -> void:
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func _process(_d: float) -> bool:
	t += 1
	var c := current_scene
	if c == null: return false
	nv = c.get_node_or_null("NhanVat")
	match t:
		10:
			nv._nap_hinh("kim_giao")
			nv.position = Vector3(0, 0, 4)
			phim(KEY_N, true); phim(KEY_N, false)
		12:
			print("cuoi=", nv.cuoi, " ngua hien=", nv.hinh_ngua.visible, " nguoi hien=", nv.hinh.visible, " anim=", nv.hinh_ngua.animation)
			phim(KEY_D, true); x0 = nv.position.x
		42:
			print("sau 1s phi: dx=", snappedf(nv.position.x - x0, 0.1), " van=", snappedf(nv.van.length(), 0.1), " anim=", nv.hinh_ngua.animation, " lat=", nv.hinh_ngua.flip_h)
			phim(KEY_D, false)
		70:
			print("dung: anim=", nv.hinh_ngua.animation)
			root.get_node("ChuyenCanh").di_toi("res://canh/trung_chau/ngu_hanh_dien/ngu_hanh_dien.tscn", "Nam")
		130:
			print("sang ", c.name, ": bo=", nv.bo_hinh, " cuoi=", nv.cuoi, " ngua hien=", nv.hinh_ngua.visible)
			phim(KEY_J, true); phim(KEY_J, false)
		134:
			print("bam J: cuoi=", nv.cuoi, " trang_thai=", nv.trang_thai, " ngua hien=", nv.hinh_ngua.visible)
			return true
	return false
