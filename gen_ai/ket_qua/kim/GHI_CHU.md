# Kim — làm lại đòn cho mượt (11/12/2026, đang làm dở)
Lý do: đòn cũ chỉ ~10 khung, nhảy cóc (J3 ngang bỏ khung 3–7), K nam giáo là J1 chép lặp, vệt chém kiểu vẽ tay.
PixelLab: nam giáo 90576756-249a-41e6-8c82-facc525b14be (Idle), nữ kiếm 720a5926-b326-41df-b2f4-7911384cc529 (Kiem_sau_lung).
Tải về: bash tai_kim.sh (scratchpad) = tải ZIP 2 nhân vật, giải nén vào nam_giao_v3/dl_kvk, nu_kiem_v3/dl_kvk.
Khung đầu J1: bd_moi/ (hình xoay đặt giữa ô 160 nam / 144 nữ), upload trong bd_moi/upload.txt.
J1 mới (pixminimax 12 khung, 1 lượt/hướng):
- Nam: J1m_dam_ngang/west (tốt), J1m_dam_xuong/south (khung 5 vệt trắng -> bỏ), J1m_dam_len2/north (khung 4–6 mất giáo -> bỏ; bản J1m_dam_len quay mặt ra trước, bỏ).
- Nữ: J1m_chem_ngang2/west (khung 6–7 vệt cong -> bỏ; bản J1m_chem_ngang vệt nặng, bỏ), J1m_chem_xuong/south (khung 5 vệt -> bỏ),
  J1m_chem_len2/north (khung 5 vệt -> bỏ; bản J1m_chem_len quay mặt, bỏ).
- xoa_vet làm thủng lưỡi kiếm xám -> với Kim chỉ bỏ khung có vệt, không lọc.
Còn lại: upload khung 12 của J1 làm khung đầu JJ/JJJ/K; nam JJ quét ngang, JJJ nhảy đập giáo, K bách điểm thương (16 khung);
nữ JJ vạt kiếm lên, JJJ xoay người chém vòng, K kim quang (16 khung). Rồi hiệu ứng vfx_workbench, sửa BO kim_giao/kim_kiem, GIF duyệt.
Kích thước: nhan_vat.gd CO_NGUOI (kim_giao 1.2, kim_kiem 1.15, ...) đã vào game.

## Làm lại Kim cho mượt (11/12/2026, tài khoản PixelLab mới)
- Nhân vật nhập lại ở tài khoản mới: nam giáo 8acd4ad9-e943-408f-beae-3087bc4e4a96, nữ kiếm 8c45647a-7cf2-43df-a835-771f5f6c2464.
  Tải: scratchpad tai_kim2.sh (chép hoạt cảnh vào dl_kvk/Idle hoặc dl_kvk/Kiem_sau_lung).
- Đòn mới 12 khung (K 16 khung), JJ/JJJ/K bắt đầu từ khung cuối J1: J1m_*, J2m_*, J3m_*, Km_* (nam J3 lên: J3m_dap_len2).
  Thư mục *_s = đã bỏ mảnh vụn AI (`../tho/xoa_vet.py ... chi_manh`); khung có vệt cong AI thì bỏ hẳn (xem BO kim_giao/kim_kiem).
- Hiệu ứng mới: `python tools/vet_kim.py` (vệt vàng bám mũi vũ khí, tia lửa, chớp, vòng chấn, cột sáng K nữ)
  -> vfx/kimv_<giao|kiem>_<don>_<huong>; rồi `python tools/nhan_vat_pixellab.py kim_giao kim_kiem`. Xem duyet/kim_*_moi.gif.
- Kích thước đồng nhất: CO_NGUOI trong nhan_vat/nhan_vat.gd (kim_giao 1.2, kim_kiem 1.15, ...).
