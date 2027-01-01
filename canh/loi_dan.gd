extends Node
## Dòng chữ dẫn truyện khi bước vào bản đồ lần đầu trong một lần chơi (ví dụ nhảy mốc thời gian sau trận cháy).

@export var chu := ""
static var da_hien := {}


func _ready() -> void:
	if chu == "" or da_hien.has(chu):
		return
	while ChuyenCanh.dang:
		await get_tree().process_frame
	await get_tree().create_timer(0.4).timeout
	if not is_inside_tree() or ChuyenCanh.gio_chu > 0.0:      # nhiệm vụ đang nhắc cách chơi: nhường, lần sau vào bản đồ mới hiện
		return
	da_hien[chu] = true
	ChuyenCanh.bao(chu)
	ChuyenCanh.gio_chu = 4.5
