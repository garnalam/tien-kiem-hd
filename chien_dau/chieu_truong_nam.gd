extends "res://chien_dau/chieu_truong_chung.gd"
## Một lần ra chiêu 1-5 của Thủy trượng nam (Giang Trạm). Hình hiệu ứng phát lại y như ảnh động đã duyệt (tools/gif_chieu_truong_nam.py):
## tools/ghep_truong_nam.py ghi sẵn từng nhịp 0,03 giây hình nào nằm đâu (chien_dau/truong_nam_hu<n>.gd), lúc nào trúng đòn. Trượng đánh xa: người đứng yên.
## Chiêu 4 Khiên Xoáy Đáy Hồ: chưa có đồng đội nên khiên nước bọc chính anh, đang có khiên thì miễn thương.

const KHUNG := preload("res://chien_dau/thuy_truong_kn.gd").CHIEU
const HU := [preload("res://chien_dau/truong_nam_hu1.gd"), preload("res://chien_dau/truong_nam_hu2.gd"), preload("res://chien_dau/truong_nam_hu3.gd"),
	preload("res://chien_dau/truong_nam_hu4.gd"), preload("res://chien_dau/truong_nam_hu5.gd")]
# khung đòn chính: 1 dòng kim nước phóng ra, 2 hà hơi giá, 3 hất trượng (bọt vỡ), 4 nắm tay (khiên vỡ tung), 5 rồng lớn khè nước
const CHAM := [{"trai": 29, "xuong": 29, "len": 29}, {"trai": 14, "xuong": 14, "len": 14}, {"trai": 38, "xuong": 38, "len": 38},
	{"trai": 37, "xuong": 37, "len": 37}, {"trai": 60, "xuong": 60, "len": 60}]
const NGHI := [0.5, 0.6, 0.6, 0.6, 0.9]        # sau đòn chính bao lâu thì được cắt sang đòn khác / đi tiếp
const NUOC := Color(0.55, 0.85, 1.0)
# chiêu 3: hai cụm bọt, mỗi cụm [đòn lúc bọt ôm lấy quái, đòn lúc bọt vỡ] trong bảng DON; quái trúng đòn đầu thì bị nhốt giữa bọt tới lúc vỡ
const BOT := [[0, 2], [3, 5]]
const HUT := 0.18           # bao nhiêu giây thì quái bị hút vào giữa bọt
const TUNG := 8.0           # bọt vỡ hất quái lên mạnh cỡ nào (m/giây)
const TAM := ["kn_trnam1_0", "kn_trnam2_0", "kn_trnam3_0", "kn_trnam4_0", "kn_trnam5_0"]      # giữ sẵn trong bộ nhớ

var nhot := {}              # chiêu 3: con quái đang bị nhốt -> [cụm bọt, giây bị bắt, chỗ đứng lúc bị bắt, thứ mấy trong cụm]

var da_vo := {}             # chiêu 3: con đã bị bọt nổ hất lên; đứng giữa hai cụm thì cụm còn lại không bắt nó lần nữa


func _init() -> void:
	bang = KHUNG
	ds_hu = HU
	ten_tam = "kn_trnam"
	cham = CHAM
	nghi = NGHI
	dai_tong = [3.0, 3.0, 3.0, 3.0, 6.0]
	mau_sang = NUOC


func _vao(cach: float) -> void:
	super._vao(cach)
	match so:
		0: _dat_tam(hu, 4, 0.9)
		1: _dat_tam(hu, 3, 2.4)
		2: _dat_tam(hu, 2, 2.0)
		4: _dat_tam(hu, 2, 1.8)


func _chay(delta: float) -> void:
	if so == 2:
		_bot_vo()
	super._chay(delta)
	if so == 2:
		_bot_nhot()
	mien = so == 3 and t > 0.6 and t < tc + 0.1      # chiêu 4: khiên nước đang bọc
	if so >= 3:
		_nhin(huong * (2.4 if mat == "trai" else 3.0) if t < so_nhip * NHIP - 0.3 else Vector3.ZERO)


## Chỗ cụm bọt i trên mặt đất.
func _cho_bot(i: int) -> Vector3:
	var e: Array = hu.DON[mat][BOT[i][0]]
	var doi := _keo_o(_toi_goc(Vector2(e[1], e[2])), keo_chan_toi)
	return _the_gioi(e[1] + doi.x, e[2] + doi.y, 0.0)


## Giữa cụm bọt i đang cao bao nhiêu mét: đọc từ chính hình bọt của nhịp này (hình vẽ sau cùng ở chỗ đó), để quái luôn nằm giữa bọt.
func _cao_bot(i: int) -> float:
	var e: Array = hu.DON[mat][BOT[i][0]]
	var k := t / NHIP
	var c := []
	for n: int in [int(k), int(k) + 1]:
		n = mini(n, so_nhip - 1)
		var cao_ := -1.0
		for j in range(p_buoc[n], p_buoc[n + 1]):
			var dk := p_ve[j * 6 + 3]
			if absf(dk - e[2]) < 5.0 and absf(p_ve[j * 6 + 1] - e[1]) < 9.0:
				cao_ = (dk - p_ve[j * 6 + 2]) / MY
		c.append(cao_)
	return c[0] if c[1] < 0.0 else c[1] if c[0] < 0.0 else lerpf(c[0], c[1], k - int(k))


## Bọt ôm lấy con nào (trúng đòn đầu của cụm) thì hút nó vào giữa, nhấc nổi theo bọt.
func _bot_nhot() -> void:
	for i in 2:
		if t >= float(hu.DON[mat][BOT[i][1]][0]):
			continue
		for q: Node3D in _quai():
			if not nhot.has(q) and not da_vo.has(q) and da.has(["don%d" % BOT[i][0], q]):
				nhot[q] = [i, t, q.position, nhot.values().filter(func(v: Array) -> bool: return v[0] == i).size()]
	for q: Variant in nhot.keys():
		if not is_instance_valid(q) or not q.con_song():
			nhot.erase(q)
			continue
		var v: Array = nhot[q]
		var w: float = t - v[1]
		var u := smoothstep(0.0, HUT, w)
		var cho := _cho_bot(v[0]) + Vector3(0, 0, 0.06)      # nhích về phía máy quay cho hướng nào cũng thấy quái trong bọt
		if v[3] > 0:      # nhốt nhiều con: con đầu ở giữa, mấy con sau xếp quanh
			var g: float = v[3] * 2.4
			cho += Vector3(cos(g) * 0.5, 0.0, sin(g) * 0.3)
		q.mang_di((v[2] as Vector3).lerp(cho, u), maxf(0.0, _cao_bot(v[0]) - q.so.cao * 0.4) * u, 9.0 * sin(w * 4.0 + v[3]), true)


## Tới lúc bọt vỡ: con đang bị nhốt ăn đòn nổ rồi bị hất vọt lên.
func _bot_vo() -> void:
	for q: Variant in nhot.keys():
		if not is_instance_valid(q):
			nhot.erase(q)
			continue
		var d: int = BOT[nhot[q][0]][1]
		var e: Array = hu.DON[mat][d]
		if t < e[0]:
			continue
		nhot.erase(q)
		da_vo[q] = true
		for j in 2:      # đang bay lên thì cụm bọt kia vỡ không đập nó xuống
			da[["don%d" % BOT[j][1], q]] = true
		if not q.con_song():
			continue
		if _trung(q, e[4], huong * 1.2, true):
			_dung_hinh(0.1)
			tran.rung(0.12 + 0.12 * e[4])
		if q.con_song():
			q.tung_len(TUNG)


func _exit_tree() -> void:
	if so >= 3:
		_nhin(Vector3.ZERO)
