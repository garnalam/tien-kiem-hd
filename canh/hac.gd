extends Node3D
## Hạc trắng đứng trên mỏm đá: nhìn quanh, lâu lâu rỉa lông; người lại gần thì ngẩng lên nhìn theo. Hiền, không đánh ai và không ai đánh được.
## Ảnh (tools/quai_tuyet_linh.py): 12 khung 72x80, quay phải, chân ở hàng 74; 0-3 đứng, 4-11 rỉa lông.

@export var anh: Texture2D
@export var khoi: Texture2D
@export var nhan_vat: NodePath = ^"../NhanVat"
const GAN := 7.5         # người tới gần chừng này thì để ý
var nv: Node3D
var than: ThuDong
var t := 0.0
var nghi := 2.0
var ria := -1.0          # đang rỉa lông được bao lâu; âm = không


func _ready() -> void:
	nv = get_node_or_null(nhan_vat)
	than = ThuDong.tao(anh, khoi, 12, 34.0, nv.get_node_or_null("BongChan") if nv else null, 0.8)
	add_child(than)
	than.quay(false)


func _process(delta: float) -> void:
	t += delta
	var gan := nv != null and Vector2(nv.position.x - position.x, nv.position.z - position.z).length() < GAN
	if gan:
		than.quay(nv.position.x > position.x)
	if ria >= 0.0:
		ria += delta * (2.4 if gan else 1.0)
		var k := ria * 6.0
		if k < 5.0:
			than.khung(4 + int(k))
		elif k < 17.0:                         # vùi mỏ vào lông, rỉa qua rỉa lại
			than.khung([7, 8, 7, 6][int(k - 5.0) % 4])
		elif k < 20.0:
			than.khung(9 + int(k - 17.0))
		else:
			ria = -1.0
			nghi = randf_range(3.0, 7.0)
		return
	than.khung([0, 1, 2, 3, 2, 1][int(t * 2.4) % 6])
	nghi -= delta
	if nghi <= 0.0 and not gan:
		ria = 0.0
		if randf() < 0.4:
			than.quay(not than.phai)
