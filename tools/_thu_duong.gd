extends SceneTree
# luoi 0.5 trong gioi han di lai; o bi chan = va cham (cau r .35); BFS tu cho xuat phat -> cong nao khong toi duoc
var M := ["quang_truong", "ngu_hanh_dien", "hau_uyen", "thien_co_cac", "pho_tay", "cho_dong", "dich_tram"]
var i := -1
var c: Node3D
var t := 0
func _process(_d: float) -> bool:
	t += 1
	if t % 6 == 1:
		if c: c.queue_free(); c = null
		i += 1
		if i >= M.size(): print("XONG"); return true
		c = load("res://canh/trung_chau/%s/%s.tscn" % [M[i], M[i]]).instantiate()
		root.add_child(c); current_scene = c
		return false
	if t % 6 != 4: return false
	var nv := c.get_node("NhanVat") as CharacterBody3D
	var mn: Vector2 = nv.gioi_han_min; var mx: Vector2 = nv.gioi_han_max
	var sp := c.get_world_3d().direct_space_state
	var q := PhysicsShapeQueryParameters3D.new(); var s := SphereShape3D.new(); s.radius = 0.35; q.shape = s
	q.exclude = [nv.get_rid()]; q.collision_mask = nv.collision_mask
	var B := 0.5; var nx := int((mx.x - mn.x) / B) + 1; var nz := int((mx.y - mn.y) / B) + 1
	var chan := PackedByteArray(); chan.resize(nx * nz)
	for a in nx:
		for b in nz:
			q.transform = Transform3D(Basis(), Vector3(mn.x + a * B, 0.6, mn.y + b * B))
			chan[a * nz + b] = 1 if sp.intersect_shape(q, 1).size() > 0 else 0
	var o := func(p: Vector3) -> int: return clampi(int(round((p.x - mn.x) / B)), 0, nx - 1) * nz + clampi(int(round((p.z - mn.y) / B)), 0, nz - 1)
	var da := PackedByteArray(); da.resize(nx * nz)
	var hang := [o.call(nv.global_position)]; da[hang[0]] = 1
	while hang.size() > 0:
		var k: int = hang.pop_back(); var a := k / nz; var b := k % nz
		for d in [[1, 0], [-1, 0], [0, 1], [0, -1]]:
			var a2: int = a + d[0]; var b2: int = b + d[1]
			if a2 < 0 or b2 < 0 or a2 >= nx or b2 >= nz: continue
			var k2 := a2 * nz + b2
			if da[k2] == 0 and chan[k2] == 0: da[k2] = 1; hang.append(k2)
	var bao := []
	for g in c.get_node("Cong").get_children():
		var shp := (g.get_node("Vung") as CollisionShape3D).shape as BoxShape3D
		var toi := false
		for a in nx:
			for b in nz:
				var p: Vector3 = Vector3(mn.x + a * B, 0, mn.y + b * B) - (g as Node3D).global_position
				if da[a * nz + b] == 1 and absf(p.x) <= shp.size.x / 2 and absf(p.z) <= shp.size.z / 2: toi = true
		var den: Vector3 = (g as Node3D).global_position + g.vao
		bao.append("%s:%s%s" % [g.name, "toi duoc" if toi else "KHONG TOI DUOC", "" if da[o.call(den)] == 1 else " (cho den bi chan)"])
	print(M[i], " xuat phat ", nv.global_position, " -> ", ", ".join(bao))
	return false
