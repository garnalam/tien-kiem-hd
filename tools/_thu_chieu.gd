extends SceneTree
# 5 chiêu phím 1-5 của một nhân vật (NV=kim_kiem, bỏ trống = kim_kiem_nam) x 4 hướng + 1 hướng chéo, rồi các trường hợp lạ. Không cửa sổ.
# In quãng đường, sát thương 3 con quái (gần, giữa, xa), hiệu ứng còn sót. DUMP=<tệp>: ghi từng lớp hình để dựng ảnh kiểm (tools/dung_chieu.py)
var BO_NV := OS.get_environment("NV") if OS.get_environment("NV") != "" else "kim_kiem_nam"
var t := 0
var i0 := int(OS.get_environment("LUOT"))
var i := int(OS.get_environment("LUOT"))      # bắt đầu từ lượt nào (chiêu x 5 + hướng)
var nv: Node
var ds := []
var p0 := Vector3.ZERO
var log_khung := []
var f: FileAccess
var bo_qua := 0
const H := ["trai", "xuong", "len", "trai", "trai"]
const V := [Vector3(-1, 0, 0), Vector3(0, 0, 1), Vector3(0, 0, -1), Vector3(1, 0, 0), Vector3(0.8, 0, 0.6)]
func phim(k: Key, bam: bool) -> void:
	var e := InputEventKey.new(); e.physical_keycode = k; e.keycode = k; e.pressed = bam
	Input.parse_input_event(e)
func bam(k: Key) -> void: phim(k, true); phim(k, false)
func _initialize() -> void:
	if OS.get_environment("DUMP") != "": f = FileAccess.open(OS.get_environment("DUMP"), FileAccess.WRITE)
	change_scene_to_file("res://canh/trung_chau/quang_truong/quang_truong.tscn")
func _ve(sp: Sprite3D, ten: String) -> Dictionary:
	var m: ShaderMaterial = sp.material_override
	var g := sp.global_transform
	var lay := func(k: String, mac): var v = m.get_shader_parameter(k); return mac if v == null else v
	var c: Vector4 = lay.call("cat", Vector4.ZERO)
	return {n = ten, nguoc = lay.call("nguoc", 0.0), a = sp.texture.resource_path, hf = sp.hframes, vf = sp.vframes, f = sp.frame, fl = sp.flip_h, o = [sp.offset.x, sp.offset.y],
		x = [g.basis.x.x, g.basis.x.y, g.basis.x.z], y = [g.basis.y.x, g.basis.y.y, g.basis.y.z], p = [g.origin.x, g.origin.y, g.origin.z], ps = sp.pixel_size, rg = [sp.region_rect.position.x, sp.region_rect.position.y, sp.region_rect.size.x, sp.region_rect.size.y] if sp.region_enabled else [], tan = lay.call("tan", 0.0), bong = lay.call("bong", 0.0), rang = [lay.call("rang", Vector2.ZERO).x, lay.call("rang", Vector2.ZERO).y], lui = lay.call("lui", 1.0), san = lay.call("san", 0.06), nuoc = lay.call("nuoc", -1.0), tr = m.shader.resource_path.ends_with("hinh_mo.gdshader"), cat = [c.x, c.y, c.z, c.w]}
func _physics_process(_d: float) -> bool:
	var c := current_scene
	if c == null: return false
	nv = c.get_node_or_null("NhanVat")
	if nv == null or nv.tran == null: return false
	t += 1
	if OS.get_environment("HET") != "" and i >= int(OS.get_environment("HET")): return true      # chỉ chạy tới lượt này (chạy nhiều phần cùng lúc)
	var so := i / 5
	var h := i % 5
	if t == 5:
		if i == i0:
			p0 = nv.position; nv._nap_hinh(BO_NV)
			nv.gioi_han_min = Vector2(-200, -200); nv.gioi_han_max = Vector2(200, 200); nv.collision_mask = 0; nv.collision_layer = 0      # lớp 0: chạy xa không lọt cổng sang bản đồ khác
			for b: Node in c.find_children("*", "CollisionObject3D", true, false): if b != nv: b.collision_layer = 0      # bãi thử trống: tường không cản quái
		nv.position = p0; nv.huong = H[h]; nv.hinh.flip_h = h >= 3; nv.mau = nv.mau_toi_da; nv.trang_thai = nv.THUONG; nv.noi_luc = 100.0
		nv.van = Vector3.ZERO; nv.hoi_kn[BO_NV] = [0.0, 0.0, 0.0, 0.0, 0.0]
		for x: Node in get_nodes_in_group("quai"): x.queue_free()
	if t == 8 and i < 25:
		ds = []; log_khung = []
		for k in 3:
			var q: Node3D = preload("res://chien_dau/quai.gd").new()
			q.loai = "coc"; q.set("tran", nv.tran); q.set("nguoi", nv)
			nv.tran.add_child(q); q.mau = 50000.0; ds.append(q)
			q.position = nv.position + V[h] * [2.2, 4.5, 6.5][k]
	if t == 12 and i < 25: bam([KEY_1, KEY_2, KEY_3, KEY_4, KEY_5][so])
	if i < 25:
		for k in ds.size(): ds[k].nghi = 5.0; ds[k].van = Vector3.ZERO
		if t > 12 and f:
			var L := []
			if nv.hinh_danh.visible: L.append(_ve(nv.hinh_danh, "nguoi"))
			for x: Node in nv.tran.get_children():
				if x.get_script() and "chieu_" in x.get_script().resource_path:
					for k in x.hinh: if x.hinh[k].visible: L.append(_ve(x.hinh[k], k))
					if "dat" in x:
						for k in x.dat: if x.dat[k].visible:
							var md: ShaderMaterial = x.dat[k].material_override; var gl: Transform3D = x.dat[k].global_transform; var pr := {}
							for w in ["mo", "sang", "nhan", "goc", "mem", "soi"]: var gt = md.get_shader_parameter(w); pr[w] = (1.0 if w in ["mo", "nhan"] else 0.0) if gt == null else gt
							var vg: Vector4 = md.get_shader_parameter("vung"); var bu = md.get_shader_parameter("bau")
							L.append({n = k, phang = true, a = md.get_shader_parameter("anh").resource_path, p = [gl.origin.x, gl.origin.y, gl.origin.z], co = [gl.basis.x.x, gl.basis.z.z], vg = [vg.x, vg.y, vg.z, vg.w], pr = pr, bau = [bu.x, bu.y, bu.z, bu.w] if bu != null else []})
					if x.get("luoi") and x.luoi.visible:
						for sf in x.luoi.mesh.get_surface_count():
							var ar2: Array = x.luoi.mesh.surface_get_arrays(sf); var m2: ShaderMaterial = x.luoi.mesh.surface_get_material(sf)
							if m2.get_shader_parameter("toi") == null: L.append({n = "ca", tam = true, dat = false, a = m2.get_shader_parameter("anh").resource_path, d = Array(ar2[Mesh.ARRAY_VERTEX]).map(func(v): return [v.x, v.y, v.z]), uv = Array(ar2[Mesh.ARRAY_TEX_UV]).map(func(v): return [v.x, v.y])})
					var day = x.get("day")
					if day and day.visible:
						for sf in day.mesh.get_surface_count():
							var ar: Array = day.mesh.surface_get_arrays(sf)
							var rong: bool = BO_NV == "kim_giao"
							L.append({n = "day", tam = rong, dat = rong and day.mesh.surface_get_material(sf) == x.vl_rong[0], a = "res://chien_dau/kn_gn_rong.png" if rong else (x.day_anh if "day_anh" in x else "res://chien_dau/kn_nu_duoi.png"), d = Array(ar[Mesh.ARRAY_VERTEX]).map(func(v): return [v.x, v.y, v.z]), uv = Array(ar[Mesh.ARRAY_TEX_UV]).map(func(v): return [v.x, v.y])})
				elif x is Sprite3D: L.append(_ve(x, "khac"))
			for q in ds: L.append(_ve(q.hinh, "quai"))
			f.store_line(JSON.stringify({i = i, t = t - 12, n = [nv.position.x, nv.position.z], L = L}))
		if nv.trang_thai == nv.KY_NANG and (log_khung.is_empty() or log_khung[-1][1] != nv.chieu_nay.khung): log_khung.append([t - 12, nv.chieu_nay.khung])
		if t > ([260, 900, 400, 440, 460][so] if BO_NV == "thuy_quat" else [340, 320, 900, 340, 520][so] if BO_NV == "hoa_dai_dao" else [380, 460, 660, 300, 320][so] if BO_NV == "hoa_dai_dao_nu" else [380, 460, 460, 400, 460][so] if BO_NV == "hoa_tieu4_nam" else [330, 620, 400, 420, 460][so] if BO_NV == "tho_riu" else 560 if BO_NV == "thuy_truong_nu" else 420 if so == 4 else 260):
			var sot: int = nv.tran.get_children().filter(func(x): return x.get_script() and "chieu_" in x.get_script().resource_path).size()
			print("chiêu ", so + 1, " ", H[h], "/", h, " đi ", (nv.position - p0).snapped(Vector3.ONE * 0.1), " mất máu ", ds.map(func(q): return roundi(50000 - q.mau)), " khung cuối ", log_khung[-1] if log_khung else "KHÔNG RA CHIÊU", " nội lực ", roundi(nv.noi_luc), " hồi ", snappedf(nv.hoi_kn[BO_NV][so], 0.1), " sót ", sot, " tt ", nv.trang_thai, " tấm ", nv.ten_dang)
			t = 0; i += 1
			for q in ds: q.queue_free()
			ds = []
		return false
	# trường hợp lạ
	match t:
		10: nv.noi_luc = 5.0; bam(KEY_5)
		14: print("thiếu nội lực: tt ", nv.trang_thai, " (0)"); nv.noi_luc = 100.0; bam(KEY_1)
		20: print("ra chiêu 1: tt ", nv.trang_thai, " (8)"); bam(KEY_L)
		24: print("lướt lúc đang gồng: tt ", nv.trang_thai, " (8, không cắt được)")
		26: nv.bat_tu = 0.0; nv.trung_don(100.0, Vector3(3, 0, 0)); print("trúng đòn giữa chiêu: tt ", nv.trang_thai, " máu ", nv.mau, " (8, 900)")
		120: print("xong: tt ", nv.trang_thai, " tấm ", nv.ten_dang); bam(KEY_1)
		124: print("đang hồi: tt ", nv.trang_thai, " (0) hồi ", nv.hoi_kn[BO_NV][0]); bam(KEY_3)
		214: print("đòn chiêu 3 xong? tt ", nv.trang_thai, " roi ", nv.chieu_nay.roi if is_instance_valid(nv.chieu_nay) else "-"); bam(KEY_J)
		217: print("J cắt đuôi chiêu: tt ", nv.trang_thai, " (1) tấm ", nv.ten_dang)
		260: bam(KEY_5)
		280: nv.bat_tu = 0.0; nv.chieu_nay.mien = false; nv.nhay = 0.0; nv.trung_don(5000.0, Vector3(3, 0, 0)); print("gục giữa chiêu 5: tt ", nv.trang_thai, " (5) tấm ", nv.ten_dang)
		284: print("hiệu ứng bị huỷ: ", nv.tran.get_children().filter(func(x): return x.get_script() and "chieu_" in x.get_script().resource_path and x.so == 4).size(), " (0)")
		480: print("sống lại: tt ", nv.trang_thai, " nội lực ", nv.noi_luc); bam(KEY_F2)
		486: print("đổi sang ", nv.bo_hinh); bam(KEY_1)
		490: print("nhân vật chưa có chiêu: tt ", nv.trang_thai, " (0)"); nv._nap_hinh(BO_NV); nv.len_ngua(); nv.hoi_kn[BO_NV][1] = 0.0; bam(KEY_2)
		496: print("đang cưỡi ngựa bấm 2: tt ", nv.trang_thai, " cưỡi ", nv.cuoi, " (8 false)")
		640: return true
	return false
