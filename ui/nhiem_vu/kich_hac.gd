extends "res://ui/nhiem_vu/kich_coc.gd"
## Nhiệm vụ 1 của Bạch Nhạn, chuyện nhớ lại: con hạc bật lên, bổ xuống một ụ tuyết rồi nhảy ra đứng nhìn; cô bắt chước bằng chiêu 1, đáp đúng ụ ấy.
## Hạc vẽ tạm bằng tay ngay ở đây.

const DUNG := [
	"....rr..........", "...kwwk.........", ".yykkwk.........", ".....kk.........", "....kk..........", "....kk..........", "....kkk.........", ".....kwwww......",
	".....wwwwwwww...", "......wwwwwwwkk.", "......wwwwwwkkkk", ".......wwwwwkkk.", ".........d.d....", ".........d.d....", ".........d.d....", ".........d.d....", "........dd.dd..."]
const BAY := [
	"..................ww......", ".......ww........www......", ".......wwww....wwwww......", "........wwwww.wwwwww......", ".rr......wwwwwwwwww.......", "ykkkkk....wwwwwwww........",
	"yy..kkkwwwwwwwwwwkkk......", ".......wwwwwwwwwkkkkk.....", "............ddddddd.......", "................ddddd....."]
const BUNG := 0.75          # giây bay từ chỗ đứng tới ụ tuyết
const DUNG_LAI := 0.35

var hac: Sprite3D
var tam := {}
var dong_ho := 0.0
var tu_dau := Vector3.ZERO
var toi_dau := Vector3.ZERO
var ra_dau := Vector3.ZERO


func _ready() -> void:
	hac = Sprite3D.new()
	hac.pixel_size = 0.0833334
	hac.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	hac.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	hac.shaded = true
	hac.centered = false
	tam = {"dung": _anh(DUNG), "bay": _anh(BAY)}
	add_child(hac)
	super()


func _anh(hang: Array) -> ImageTexture:
	var mau := {"w": Color8(244, 248, 255), "k": Color8(40, 40, 56), "r": Color8(206, 48, 52), "y": Color8(210, 180, 96), "d": Color8(90, 84, 92)}
	var a := Image.create(hang[0].length() + 2, hang.size() + 2, false, Image.FORMAT_RGBA8)
	for y in hang.size():
		for x in hang[y].length():
			if mau.has(hang[y][x]):
				a.set_pixel(x + 1, y + 1, mau[hang[y][x]])
	var goc := a.duplicate() as Image                  # viền sẫm, không thì hạc trắng lẫn vào tuyết trắng
	for y in a.get_height():
		for x in a.get_width():
			if goc.get_pixel(x, y).a > 0.0:
				continue
			for d: Vector2i in [Vector2i.LEFT, Vector2i.RIGHT, Vector2i.UP, Vector2i.DOWN]:
				var o := Vector2i(x, y) + d
				if Rect2i(Vector2i.ZERO, a.get_size()).has_point(o) and goc.get_pixelv(o).a > 0.0:
					a.set_pixel(x, y, Color8(66, 72, 108))
	return ImageTexture.create_from_image(a)


func _ve(ten: String, p: Vector3, lat: bool) -> void:
	var t: Texture2D = tam[ten]
	hac.texture = t
	hac.offset = Vector2(-t.get_width() * 0.5, 0)
	hac.flip_h = lat
	hac.global_position = p


func _dat_bo() -> void:
	super()
	var c: Vector3 = coc[0].position
	toi_dau = Vector3(c.x, MatCao.cao_tai(c.x, c.z), c.z)
	tu_dau = toi_dau + Vector3(5.0, 0, 0.6)
	ra_dau = toi_dau + Vector3(3.4, 0, -2.4)
	dong_ho = -1.2


func _san_sang() -> bool:
	return dong_ho >= BUNG * 2.0 + DUNG_LAI


func dong() -> String:
	return "Bổ xuống đúng ụ tuyết %d/3" % thu if _san_sang() else "Xem con hạc nhảy"


func cho_toi() -> Vector3:
	return toi_dau


func _process(delta: float) -> void:
	var truoc := _san_sang()
	if dong_ho > -0.8 or may.nguoi.global_position.distance_to(toi_dau) < 8.0:      # đợi cô tới gần mới nhảy, khỏi lỡ mất
		dong_ho += delta
	var t := dong_ho
	if t < 0.0:
		_ve("dung", tu_dau, false)
	elif t < BUNG:                                    # bật lên cao rồi bổ thẳng xuống
		var k := t / BUNG
		_ve("bay", tu_dau.lerp(toi_dau, smoothstep(0.0, 0.75, k)) + Vector3(0, 0.4 + 4.0 * sin(minf(k * 1.25, 1.0) * PI * 0.5) * (1.0 - smoothstep(0.7, 1.0, k)), 0.3), false)
		if t + delta >= BUNG:
			may.nguoi.tran.bui(toi_dau)
			may.nguoi.tran.rung(0.2)
	elif t < BUNG + DUNG_LAI:
		_ve("dung", toi_dau + Vector3(0, 0.6, 0.3), false)
	elif t < BUNG * 2.0 + DUNG_LAI:
		var k := (t - BUNG - DUNG_LAI) / BUNG
		_ve("bay", toi_dau.lerp(ra_dau, k) + Vector3(0, 0.6 + 1.6 * sin(k * PI), 0), true)
	else:
		_ve("dung", ra_dau, false)
	if not truoc and _san_sang() and thu == 0:
		ChuyenCanh.bao("Tới lượt bạn. Đứng cách ụ tuyết chừng bốn bước, quay mặt vào nó rồi bấm 1.", 6.0)
	super(delta)
