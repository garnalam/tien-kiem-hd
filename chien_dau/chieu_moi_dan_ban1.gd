extends "res://chien_dau/chieu_moi.gd"
## Bản chơi thử đầu của phái Đàn, CẤT KHO (kho_chieu_moi.gd DAN_BAN1). đứng xa mà đỡ đòn: choáng, kéo, khiêu khích, khiên.

const TAM := ["tho_dan_song_nam", "tho_dan_song_nu", "tho_dan_gai", "kn_dan_song", "kn_dan_nut_to", "kn_dan_manh", "tho_dan_vong", "song"]


func _init() -> void:
	mau_vai = DAT
	dong_tac = [[[J, -99, 99, 1.15]], [[JJ, -99, 99, 1.15]], [[JJJ, -99, 99, 1.2]], [[K, -99, 99, 1.25]], [[HAT, -99, 99, 1.3]]]
	nghi = [0.25, 0.6, 0.35, 0.3, 0.2]
	dai_tong = [4.0, 2.5, 2.0, 2.5, 9.0]


func _lam(_delta: float) -> void:
	if so == 4 and _con_buff() and nguoi.khien <= 0.0:      # khiên vỡ thì thôi phản đòn
		_tat_buff()


## Vòng tiếng đàn nằm trên đất, lan ra tới bán kính r.
func _vong_am(p: Vector3, r: float, giay: float) -> void:
	var s: Sprite3D = tran.hieu_ung_dat("kn_dan_song", 5, 2, 10, 300, 164, Vector2(150, 82), p, 9.0 / giay)
	s.scale *= r * 2.0 / 11.0


# ---------------- 1. Dội Âm: sóng âm làm choáng, mình được một lớp khiên mỏng

func _chieu_1() -> void:
	var nu: bool = nguoi.bo_hinh.ends_with("_nu")
	nguoi.them_khien(nguoi.mau_toi_da * 0.08, 6.0)
	_ban({"tam": ["tho_dan_song_nu" if nu else "tho_dan_song_nam", 4, 3, 12, 16.0, 1.5, true], "mau": DAT, "toc": 21.0, "ban_kinh": 1.0},
		func(q: Node3D) -> void:
			_vong_am(q.position, 1.6, 0.3)
			tran.no(q.position + Vector3(0, 0.9, 0.3), 1.0, DAT)
			tran.rung(0.2)
			_danh(q, 2.8, 2.0, true)
			_choang(q, 1.3))


# ---------------- 2. Dây Đất: dây đàn quấn lấy địch ở xa, kéo về trước mặt

func _chieu_2() -> void:
	var q := _con_don(11.0)
	if q == null:
		_vong_am(goc2 + huong * 2.0, 1.6, 0.3)
		return
	_danh(q, 1.0, 0.0)
	tran.no(q.position + Vector3(0, 0.8, 0.3), 0.8, DAT)
	if q.con_song():
		_keo(q, 1.7, 0.42, ["kn_dan_manh", 6, 1, 6, 1.0], func(b: Node3D) -> void:
			_vong_am(b.position, 1.5, 0.3)
			tran.rung(0.3)
			_danh(b, 2.2, 0.0, true)
			_choang(b, 1.0))


# ---------------- 3. Khúc Thách Đấu: tiếng đàn lan rộng, ai nghe thấy cũng đau và xông tới đánh mình

func _chieu_3() -> void:
	var p := goc2
	var r := 8.6
	for i in 2:
		_hen(0.16 * i, _vong_am.bind(p, r - 2.5 * i, 0.5))
	tran.vong_chan_tho(p)
	tran.rung(0.25)
	for q: Node3D in _quai():
		var xa_ := _cach(q, p)
		if xa_ > r:
			continue
		_hen(xa_ * 0.045, func() -> void:
			if _danh(q, 1.7, 0.0) and q.con_song():
				q.khieu_khich(4.0))


# ---------------- 4. Địa Chấn Khúc: tiếng đàn chạy ngầm dưới đất, nổ tung dưới chân địch

func _chieu_4() -> void:
	var p := MatCao.san(_cho_danh(6.0))
	var v := _phang(p - goc2)
	var n := clampi(int(v.length() / 1.0), 0, 12)
	for i in range(1, n):
		var cho := MatCao.san(goc2 + v * (float(i) / n))
		_hen(0.04 * i, func() -> void:
			_gai(cho, 0.6)
			_vung(cho, 0.8, 0.7, 1.0, false, 0.0, "ngam"))
	_hen(0.04 * n + 0.08, func() -> void:
		var tam_ := MatCao.san(dich.position) if _co_dich() and _phang(dich.position - p).length() < 1.5 else p
		var s: Sprite3D = tran.hieu_ung_dat("kn_dan_nut_to", 4, 1, 4, 264, 144, Vector2(132, 72), tam_, 7.0)
		s.scale *= 0.55
		_gai(tam_, 1.5)
		for i in 6:
			var g := TAU * i / 6.0
			_gai(tam_ + Vector3(cos(g) * 1.7, 0, sin(g) * 1.3), 1.0)
		_vong_am(tam_, 2.8, 0.35)
		tran.rung(0.45)
		_vung(tam_, 2.7, 3.0, 3.0, true, 8.0))


func _gai(p: Vector3, co: float) -> void:
	var s: Sprite3D = tran.hieu_ung_dat("tho_dan_gai", 5, 4, 17, 65, 40, Vector2(32, 35), p, 20.0, randf() < 0.5)
	s.scale *= co


# ---------------- 5. Khiên Cộng Hưởng: tám giây khiên dày, ai đánh vào thì đòn dội ngược lại

func _chieu_5() -> void:
	nguoi.them_khien(nguoi.mau_toi_da * 0.28, 8.0, 0.6)
	_bat_buff("Khiên Cộng Hưởng", 8.0)
	_vong_am(nguoi.position, 2.6, 0.4)
	tran.rung(0.2)


func bi_danh(ai: Node3D, luong: float) -> void:
	_vong_am(nguoi.position, 2.0, 0.25)
	if ai == null or not ai.has_method("trung_don") or not ai.con_song():
		return
	tran.no(ai.position + Vector3(0, 0.9, 0.3), 1.0, DAT)
	ai.trung_don(luong * 0.6 + sat * 1.2, _phang(ai.position - nguoi.position).normalized() * 6.0, true, "chuan")
