extends "res://chien_dau/chieu_truong_chung.gd"
## Một lần ra chiêu 1-5 của Thủy trượng nữ (Nguyệt Triều). Hình hiệu ứng phát lại y như ảnh động đã duyệt (tools/gif_chieu_truong_nu.py, tools/ghep_truong_nu.py).
## Chiêu 2 Sóng Đóng Băng: sóng trùm rồi thì quái kẹt tại chỗ tới lúc băng vỡ. Chiêu 3 Lặn Triều: cô lặn mất, quái quay sang đánh tượng nước.
## Chiêu 4 Đèn Lồng Trăng: đèn đang treo thì nuốt hết đòn đánh vào cô. Chiêu 5 Hóa Bóng Nước: con nào đứng trong trận thì chính hình nó hóa thành nước rồi vỡ tan, to nhỏ theo con đó.

const KHUNG := preload("res://chien_dau/thuy_truong_nu_kn.gd").CHIEU
const HU := [preload("res://chien_dau/truong_nu_hu1.gd"), preload("res://chien_dau/truong_nu_hu2.gd"), preload("res://chien_dau/truong_nu_hu3.gd"),
	preload("res://chien_dau/truong_nu_hu4.gd"), preload("res://chien_dau/truong_nu_hu5.gd")]
# khung đòn chính: 1 trăng vỡ, 2 sóng băng vỡ, 3 tượng nổ, 4 thả đèn, 5 nắm tay (bầy quái nước vỡ)
const CHAM := [{"trai": 46, "xuong": 46, "len": 46}, {"trai": 41, "xuong": 41, "len": 41}, {"trai": 41, "xuong": 41, "len": 41},
	{"trai": 53, "xuong": 53, "len": 53}, {"trai": 54, "xuong": 54, "len": 54}]
const NGHI := [0.5, 0.6, 0.6, 0.7, 1.65]        # sau đòn chính bao lâu thì được cắt sang đòn khác / đi tiếp (chiêu 5: đợi đáp xuống đất)
const ANH_TRANG := Color(0.6, 0.85, 1.0)
const TAM := ["kn_trnu1_0", "kn_trnu2_0", "kn_trnu3_0", "kn_trnu4_0", "kn_trnu5_0", "kn_trnu_vo"]      # giữ sẵn trong bộ nhớ
const TRAN_RONG := 3.4      # chiêu 5: bán kính trận (m)
const GAN := [0.0, 0.0, 0.0, 0.0, 0.0]      # địch đứng gần cỡ nào chiêu cũng rơi đúng vào nó
const THEM := 1.5           # địch đứng xa thì rơi xa thêm, nhiều nhất chừng này m

var xa_goc := 0.0           # chỗ rơi trong ảnh động duyệt cách cô bao nhiêu m (theo hướng chính)
var keo := 0.0              # dời thêm bao nhiêu m cho đúng chỗ địch

var bay: Array = []         # chiêu 5: những con đang hóa nước
var cho_vo: Array = []      # chỗ từng con vỡ


func _init() -> void:
	bang = KHUNG
	ds_hu = HU
	ten_tam = "kn_trnu"
	trong_mo = true
	cham = CHAM
	nghi = NGHI
	dai_tong = [3.0, 3.0, 3.0, 3.0, 6.0]
	mau_sang = ANH_TRANG
	tam_hu = {"kn_trnu_vo": Vector2(5, 5)}
	gan_sat = [0.0, 0.0, 0.0, 0.0, 0.0]


func _vao(cach: float) -> void:
	super._vao(cach)
	xa_goc = hu.XA[mat]
	keo = _tinh_keo()


## Chỗ con địch đang nhắm lệch bao nhiêu m so với chỗ rơi gốc (không có địch thì giữ như ảnh động duyệt).
func _tinh_keo() -> float:
	if so == 2 or not is_instance_valid(dich) or not dich.con_song():
		return keo
	var v := dich.position - goc
	var d_ := absf(v.x) if mat == "trai" else absf(v.z)
	return clampf(d_, GAN[so], maxf(9.5, xa_goc + THEM)) - xa_goc


func _doi_don() -> Vector2:
	return Vector2(keo * MX, 0) if mat == "trai" else Vector2(0, keo * MZ * signf(huong.z))


## Hình ở quanh cô thì đứng yên, hình bay đi thì dời dần theo lúc bay, hình ở chỗ địch thì dời hết.
func _doi_cho(dk: int, cx: float, _cy: float) -> Vector2:
	var m: Array = hu.MOC
	var w := 0.0
	var toi := cx / MX if mat == "trai" else dk / MZ * signf(huong.z)      # hình đang cách cô bao nhiêu m
	match so:
		0: w = pow(smoothstep(0.0, 1.0, (t - m[0]) / (m[1] - m[0])), 1.6)
		1:
			if t >= m[1]:
				w = 1.0
			elif dk < 9000:
				w = clampf(toi / xa_goc, 0.0, 1.0)
		3:
			if t >= m[1] and dk < 9000:      # đèn từ chỗ treo bay tới địch: càng tới gần càng dời nhiều
				w = clampf((toi / xa_goc - 0.5) / 0.38, 0.0, 1.0)
		4: w = 0.0 if dk == 1 or dk == 9996 else 1.0      # nữ thần đứng yên, trận và ánh trăng dời
	var r := _doi_don() * w
	if mat != "trai" and dk > 9000:      # hình nổi không có chỗ đứng trên đất: đánh chéo thì tự lệch theo
		r.x = w * (xa_goc + keo) * ke * MX
	return r


func _chay(delta: float) -> void:
	var moc_rieng: Array = hu.MOC
	var chot := 0.0      # địch còn đi thì bám theo, tới lúc này thì chốt chỗ rơi
	match so:
		0: chot = moc_rieng[1] - 0.05
		1: chot = moc_rieng[0]
		3: chot = moc_rieng[1] + 0.2
		4: chot = moc_rieng[3]
	if t < chot:
		keo = lerpf(keo, _tinh_keo(), 1.0 - exp(-10.0 * delta))
	super._chay(delta)
	match so:
		1:
			if da.has("don1") and _mot_lan("ket"):      # sóng trùm: kẹt trong sóng, trong băng
				for q: Node3D in _quai():
					if da.has(["don1", q]):
						q.troi_chan(moc_rieng[1] - t + 0.02)
		2:
			mien = t > moc_rieng[0] and t < moc_rieng[2] + 0.3
			if t > moc_rieng[1] and t < moc_rieng[3]:      # tượng nước dụ quái
				for q: Node3D in _quai():
					if (q.position - goc).length() < 9.0:
						q.bi_du(goc, 0.1)
		3:
			mien = t > moc_rieng[0] and t < moc_rieng[1]
		4:
			_hoa_nuoc(moc_rieng)
	if so != 2:
		var nhin := 2.4 if mat == "trai" else 3.0
		if mat == "xuong" and so == 0 and t < moc_rieng[0]:
			nhin = 0.0      # trăng còn ở trên đầu: đừng hạ máy quay kẻo mất đỉnh trăng
		elif so == 4:
			nhin = {"trai": 2.4, "xuong": 0.8, "len": 3.6}[mat]      # chừa chỗ cho đầu nữ thần / ngọn ánh trăng
		_nhin(huong * nhin * clampf((xa_goc + keo) / xa_goc, 0.3, 1.0) if t < so_nhip * NHIP - 0.3 else Vector3.ZERO)


# ---------------------------------------------------------------- chiêu 5: quái hóa nước rồi vỡ

## moc_rieng: lúc bắt đầu hóa nước, lúc con đầu tiên vỡ, lúc nữ thần tan, lúc bắt đầu vẽ trận.
func _hoa_nuoc(moc_rieng: Array) -> void:
	_toi_troi(hu.TOI[mini(int(t / NHIP), hu.TOI.size() - 1)] if t < so_nhip * NHIP else 0.0)
	var tam_tran := _the_gioi((xa_goc + keo) * MX, 0.0, 0.0) if mat == "trai" else _the_gioi(0.0, signf(huong.z) * (xa_goc + keo) * MZ, 0.0)
	var trong_tran := func(q: Node3D) -> bool: return Vector2(q.position.x - tam_tran.x, q.position.z - tam_tran.z).length() < TRAN_RONG
	if t > moc_rieng[3] + 0.6 and t < moc_rieng[0]:      # trận vẽ xong: ai đứng trong trận là kẹt lại
		for q: Node3D in _quai():
			if trong_tran.call(q):
				q.troi_chan(0.1)
	if t >= moc_rieng[0] and _mot_lan("bat"):
		bay = _quai().filter(trong_tran)
		bay.sort_custom(func(a: Node3D, b: Node3D) -> bool: return a.position.x < b.position.x)
		cho_vo.resize(bay.size())
	var nhip_vo := minf(0.17, 0.6 / maxf(bay.size(), 1.0))      # đông quá thì vỡ dồn dập hơn
	for j in bay.size():
		var w: float = t - moc_rieng[1] - nhip_vo * j
		if w < 0.0:
			var q = bay[j]
			if is_instance_valid(q) and q.con_song():
				q.troi_chan(0.1)
				q.hoa_nuoc(smoothstep(0.0, 1.0, (t - moc_rieng[0] - minf(0.1, 0.4 / bay.size()) * j) / 0.45))
			continue
		if _mot_lan("vo%d" % j):
			var q = bay[j]
			if is_instance_valid(q) and q.con_song():
				cho_vo[j] = [q.position, q.so.cao]
				_trung(q, 3.2, (q.position - goc).normalized() * 5.0, true, 3.0)
				if q.con_song():
					q.hoa_nuoc(0.0)      # còn sống thì trở lại hình cũ; gục thì tan luôn trong hình nước
				tran.rung(0.3)
				_dung_hinh(0.03)
		if cho_vo[j] == null:
			continue
		var p: Vector3 = cho_vo[j][0] + Vector3(0, cho_vo[j][1] * 0.5, 0.35)
		var z: float = 0.35 + cho_vo[j][1] / NY * 1.5 / 128.0
		if w < 0.75:
			_mo(_lop("no%d" % j, "kn_trnu_vo", mini(9, int(w * 15.0)), p, Vector2.RIGHT, z), 1.0 - smoothstep(0.45, 0.75, w))
		else:
			_tat("no%d" % j)
		if w < 0.3:
			_lop("chop%d" % j, "kn_trnu_vo", 10 + int(w * 24.0), p + Vector3(0, -0.2, 0.1), Vector2.RIGHT, z * 0.6)
		else:
			_tat("chop%d" % j)


func _exit_tree() -> void:
	_toi_troi(0.0)
	for q in bay:      # chiêu bị ngắt giữa chừng: trả lại hình cũ
		if is_instance_valid(q) and q.con_song():
			q.hoa_nuoc(0.0)
	if so != 2:
		_nhin(Vector3.ZERO)
