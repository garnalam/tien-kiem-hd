# Gen vũ khí (vật phẩm riêng)

Mỗi vũ khí chỉ cần **1 ảnh**: vũ khí nằm ngang, mũi hoặc lưỡi chĩa sang phải. Từ ảnh đó tôi tự làm ra:
- hình cầm trên tay (xoay theo từng khung đòn đánh)
- hình đeo sau lưng (xiên chéo, có vỏ nếu là đao/kiếm)
- icon trong túi đồ
- màu vệt chém

**Kích thước:** dài khoảng **0,7–1 lần chiều cao nhân vật**, trọng kiếm và trượng dài hơn. Để AI vẽ đúng tỉ lệ, tải ảnh `kim1_nam` lên cùng và nói "same pixel size as the reference character".

**Câu lệnh mẫu:**
```
pixel art game weapon sprite, {VŨ KHÍ}, lying horizontally with the tip pointing right, same pixel size and outline style as the reference character, 16-bit JRPG xianxia style, limited palette, plain pure white background, no hand, no text, no shadow
```

Lưu vào `gen_ai/dau_vao/` với tên `vk_<nhóm>_<tên>.png`, ví dụ `vk_kiem_thanh_phong.png`.

## Nhóm vũ khí

Mỗi nhóm có **một kiểu đòn riêng**. Mọi vũ khí trong cùng nhóm dùng chung bộ động tác, nên thêm vũ khí mới chỉ tốn 1 ảnh.

| Nhóm | Cách đánh | Đeo sau lưng | Ví dụ {VŨ KHÍ} |
|---|---|---|---|
| `kiem`: kiếm, đao một tay | Nhanh, chém 3 đòn | Xiên chéo, có vỏ | `a slender straight jian sword with a gold guard and red tassel` · `a curved dao saber with a white jade hilt` |
| `trong`: trọng kiếm hai tay | Chậm, đòn nặng, hất mạnh | Dựng đứng sau lưng | `a huge broad greatsword with stone-like blade and bronze runes` |
| `song`: song đoản kiếm | Rất nhanh, đòn ngắn | Hai thanh bắt chéo | `a pair of short twin daggers with green jade handles` (gen 1 thanh là đủ) |
| `truong`: trượng, côn | Tầm dài, quét vòng | Ngang lưng | `a long wooden staff with a glowing crystal on top` |
| `quat`: quạt, phất trần (thầy phép) | Đánh nhẹ, chiêu phép mạnh | Giắt hông | `a folding war fan with white silk and gold ribs` |

**Quy tắc đề xuất:** mỗi môn phái dùng 1–2 nhóm. Nhân vật của phái nào chỉ cần bộ động tác cho nhóm vũ khí của phái đó, nên không phải gen 20 nhân vật × 5 nhóm.

## 10 vũ khí để thử (mỗi hệ 2)

| Tên file | {VŨ KHÍ} |
|---|---|
| `vk_kiem_kim_cuong.png` | a straight jian sword with silver blade and gold dragon guard |
| `vk_kiem_tuyet_anh.png` | a curved dao saber with white blade and red tassel |
| `vk_song_thanh_dang.png` | a short dagger with a vine-wrapped green handle |
| `vk_truong_bach_thao.png` | a long wooden staff with leaves and a green crystal on top |
| `vk_kiem_bich_thuy.png` | a slender jian sword with a translucent blue blade like water |
| `vk_quat_bang_tam.png` | a folding fan made of ice crystal |
| `vk_kiem_xich_viem.png` | a jian sword with a red-orange blade and flame-shaped guard |
| `vk_trong_phuong_hoang.png` | a large greatsword with a phoenix-feather shaped red and gold blade |
| `vk_trong_hau_tho.png` | a huge greatsword with a stone blade and bronze runes |
| `vk_truong_thach_son.png` | a heavy iron staff with rock-like bands |
