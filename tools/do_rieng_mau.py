"""Bậc 1-5 của 16 người Mộc, Thủy, Hỏa, Thổ: (tên gọi trên bảng, mũ, áo). Bậc 6 và vùng Kim ở do_rieng.py. Nguồn: docs/truyen_nhan_vat/vung_*.md"""
M = {
 # Lâm Vọng: rừng già, nhà trên cây, bịt mắt nghe gió, bầy sói gió, hươu trắng
 'moc_cung': [('Áo thợ săn nhỏ', 'a thin braided vine cord around the forehead', 'a young hunter outfit: a rough cream tunic with a leaf green sash, a small leather pouch, rolled brown trousers, straw sandals'),
  ('Áo tơi mưa rừng', 'a leaf green cloth head scarf knotted at the back', 'a short rain cape of dry golden straw over the shoulders down to the elbows, a dark green tunic, brown trousers with leg wraps'),
  ('Giáp trúc nghe gió', 'a white cloth blindfold pushed up on the forehead with two long tails behind', 'dark green light armour with rows of split bamboo plates on the chest and the forearms, a brown belt, green trousers, boots'),
  ('Áo da hươu', 'a brown leather band with a small golden leaf in front', 'a long soft light brown deer skin coat with white spots along the hem, golden leaf clasps, a green inner tunic, dark boots'),
  ('Giáp sói gió', 'a dark green band with two short white fur tassels at the side', 'white grey wolf fur draped over one shoulder, dark forest green leather armour with silver wind swirls, a silver belt, dark trousers and boots')],
 # Kha Trì: canh cây gậy khô bảy năm, chuỗi hạt gỗ
 'moc_gay_nam': [('Áo vá canh gậy', 'a dry twig as a hairpin through the bun', 'a patched pale grey green robe tied with a straw rope, rolled sleeves, straw sandals, a short string of wooden beads'),
  ('Áo hái thuốc', 'a plain brown cloth wrapped around the bun', 'a brown herb gatherer vest over a cream robe, a woven strap across the chest, bundles of green herbs at the belt, leg wraps'),
  ('Giáp vỏ cây', 'a ring of twisted roots with two fresh green sprouts around the bun', 'armour of curved brown tree bark plates tied with green vines on the chest and shoulders over a dark green robe, a long wooden bead necklace'),
  ('Áo cổ thụ', 'a green jade ring around the bun with one short green ribbon', 'a clean white long robe with one big green old tree painted climbing up from the hem, a broad brown belt, wooden beads'),
  ('Áo thầy thuốc', 'a soft flat dark green doctor cap with a small jade button', 'a deep moss green long coat with wide sleeves and cream cuffs, a belt full of small golden medicine pouches, a small brown gourd, wooden beads')],
 # Thanh Nha: Vách Dây Leo, bồ công anh, chim, rừng phong, hoa tím
 'moc_cung_nu': [('Áo đu dây', 'a green vine wound around the root of the ponytail', 'a short leaf green wrapped tunic with cream long sleeves, a brown rope belt, dark brown leggings, soft boots'),
  ('Áo bồ công anh', 'one round white dandelion puff at the root of the ponytail', 'a cream tunic with yellow dandelions along the hem, a broad brown leather belt, a knee long green skirt over brown leggings, boots'),
  ('Giáp lá phong', 'a small golden maple leaf ornament at the ponytail', 'light armour made of overlapping red and orange maple leaves on the shoulders, the chest and the hips over a dark brown tunic, leggings, tall brown boots'),
  ('Áo chim bói cá', 'two bright blue feathers at the ponytail', 'a kingfisher outfit: a bright turquoise blue short jacket with feather shaped sleeve edges, an orange collar and sash, a knee long blue skirt, white leggings, orange boots'),
  ('Áo tử đằng', 'a hanging cluster of purple wisteria flowers at the ponytail', 'a fitted dark green bodice with long sleeves, a knee long skirt made of hanging purple wisteria blossoms, white leggings, green boots')],
 # Đỗ Linh Chi: chữa bệnh trước, đánh sau; đồ người Việt
 'moc_gay': [('Áo bà ba nâu', 'a plain bamboo hairpin', 'simple Vietnamese country clothes: a plain brown long sleeved blouse with a round collar, a cream waist cloth, wide black silk trousers'),
  ('Áo chăm người bệnh', 'a soft white cloth tied over the top of the hair', 'a pale green tunic with a long clean white apron, a brown medicine bag strap across the chest, white trousers'),
  ('Giáp nan trúc', 'a green jade hairpin shaped like bamboo leaves', 'light armour woven from fresh green bamboo strips on the chest and the shoulders over a long white dress with pale green sleeves'),
  ('Áo tứ thân sen hồng', 'one pink lotus flower at the hair bun', 'a Vietnamese four panel dress: an open deep green outer coat with two long front panels tied at the waist, a pink inner bodice up to the neck, a lotus pink sash, a long black skirt'),
  ('Áo Nhật Bình', 'a thin dark green silk ring close around the hair bun with a golden pin', 'a Vietnamese court lady robe: a stately long emerald green coat with a wide square collar of golden patterns, wide sleeves ending in bands of five colours, a long white skirt below')],
 # Giang Trạm: nhặt ở bến cảng, tập dưới đáy hồ, giữ luật
 'thuy_truong': [('Áo trẻ bến cảng', 'a plain blue cloth strip around the bun', 'a fisher boy outfit: a short sea blue tunic with rolled sleeves, a rope belt, cream trousers rolled to the shins, sandals'),
  ('Áo đệ tử Bích Thủy', 'a white jade hairpin through the bun', 'a strict palace disciple uniform: a neat white robe to the shins with a sea blue collar and one blue panel in front, a blue belt'),
  ('Giáp vảy lặn', 'a turquoise coral shaped hairpin', 'a tight diver armour of dark teal fish scales on the chest, shoulders and forearms, a navy waist cloth, navy trousers'),
  ('Áo phán quan', 'a small square black and silver hair crown', 'a judge robe: a straight black robe with broad silver borders and silver waves along the hem, wide sleeves, a white jade tablet hanging from the belt'),
  ('Áo đáy hồ', 'a silver hair crown shaped like a fish fin', 'a long coat that fades from midnight blue at the shoulders to bright turquoise at the hem like light under water, a pearl white high collar, a belt of white pearls')],
 # Tạ Lãng: thuyền riêng từ 15 tuổi, săn cướp biển
 'thuy_quat_nam': [('Áo thủy thủ', 'a plain indigo cloth band around the forehead', 'a young sailor outfit: an indigo short wrapped shirt with a white collar, a rope belt, loose cream trousers rolled to the shins, sandals'),
  ('Áo khoác lưới', 'a coral red cloth band around the topknot', 'a dark blue wrapped shirt with a brown fishing net worn over one shoulder, a broad leather belt with iron hooks, brown trousers, boots'),
  ('Giáp da cá mập', 'a dark blue band with one white shark tooth', 'a grey shark skin armour vest with silver edges, white sleeves tied with straps, a deep blue sash, dark trousers, boots'),
  ('Áo thương thuyền', 'a sapphire blue silk wrap around the topknot with one long ribbon', 'a rich white silk robe with painted blue ships and waves around the hem, a belt of golden coins, a blue inner collar'),
  ('Áo bão khơi', 'a dark steel band with a silver sea bird wing', 'a long storm grey coat with a high collar and white curling clouds along the hem, silver light armour on the chest, a turquoise sash, dark boots')],
 # Nguyệt Triều: sức lên xuống theo trăng
 'thuy_truong_nu': [('Áo làng biển', 'two small white shells at the hair bun', 'a seaside village dress: a simple pale lavender blue long dress with narrow sleeves and a white rope sash with small shells'),
  ('Áo triều dâng', 'a small round silver disc pin at the hair bun', 'a long cream dress whose hem turns into deep blue waves with white foam, a short pale blue shawl, a silver belt'),
  ('Giáp vỏ trai', 'a thin silver forehead chain with one round pearl', 'light armour of pearl white sea shell plates on the shoulders and the chest over a deep teal long dress, white sleeves'),
  ('Áo san hô', 'a small branch of pink coral with pearls at the hair bun', 'a coral reef gown: coral pink bodice with long sleeves, a layered skirt in pink and sea green with a frilled hem, a golden belt'),
  ('Áo đêm không trăng', 'a slim black and silver hair crown with one dark round stone', 'a deep black gown with a thin bright silver line along every edge like an eclipse, very wide sleeves with grey lining, a silver belt')],
 # Lam Tuyền: xoáy nước ngoài Vân Đảo
 'thuy_quat': [('Áo chèo thuyền', 'one small light blue flower at the hair bun', 'a boat girl outfit: a short sky blue jacket with a white collar, a white sash, a long plain cream skirt'),
  ('Áo mây Vân Đảo', 'two light blue ribbon loops at the hair bun', 'a pale blue dress with a round white cloud shaped collar on the shoulders, narrow sleeves with white cuffs, white clouds along the hem'),
  ('Giáp vảy cá', 'a silver comb shaped like a fish tail', 'light armour of shining blue green fish scales around the shoulders and the waist over a long white dress with a wavy hem'),
  ('Áo đầm sen', 'a pink lotus bud and one small green leaf at the hair bun', 'a lotus pond dress: a deep teal bodice, a wide skirt like a green lotus leaf with pink lotus petals along the hem, long pale pink sleeves'),
  ('Áo sương mưa', 'a silver comb with hanging rain drop beads', 'a misty rain gown: layered silver grey and pale blue skirts with white swirls, wide sheer sleeves, two long silver ribbons from the waist')],
 # Chu Dã: nô lệ Đấu Trường, đao sứt lưỡi, sợi xích
 'hoa_dai_dao': [('Áo nô lệ đấu trường', 'a torn grey cloth strip around the forehead', 'an arena fighter outfit: a torn dark brown sleeveless tunic, a broken iron ring with a short chain on one wrist, a rope belt, ragged grey trousers, bandaged shins'),
  ('Áo võ sĩ', 'a dark red cloth band around the forehead', 'a black leather chest harness with one leather shoulder pad over a sand coloured wrapped tunic, a dark red sash, brown trousers with leg wraps'),
  ('Giáp nứt lửa', 'a dark iron forehead plate', 'battered dark iron armour on the chest, shoulders and arms with glowing orange cracks, a torn red waist cloth, black trousers, iron shin guards'),
  ('Áo gió cát', 'a white cloth band around the forehead', 'a desert wanderer outfit: a long sleeveless sand brown coat with a flame red lining, a thick white scarf around the neck, a black shirt, black trousers, brown boots'),
  ('Giáp mặt thú', 'a black band with a golden flame plate', 'scarlet lacquered armour with black flame patterns, golden fierce beast face shoulder guards, a black belt, a long split scarlet waist cloth, black boots')],
 # Dạ Ảnh: năm năm bắt phi tiêu trong Thạch Lâm Đỏ
 'hoa_tieu4_nam': [('Áo tập bắt tiêu', 'a plain grey cloth band around the forehead, the black mask stays', 'a novice outfit: a loose dark grey tunic and trousers, bandaged forearms and shins, a rust red sash, no cape'),
  ('Áo đá đỏ', 'a dark brown cloth wrap around the forehead, the black mask stays', 'a rock coloured outfit: red brown wrapped clothes with many cloth strips around the arms and the legs, a sand coloured cloth over one shoulder, brown boots'),
  ('Giáp vảy đêm', 'a black iron forehead plate with a small golden flame, the black mask stays', 'light black scale armour with dark red edges on the chest and the shoulders, armoured gloves, two crossed belts with golden buckles, black trousers'),
  ('Áo tàn lửa', 'one long dark red feather at the ponytail, the black mask stays', 'a long narrow black night coat with a high collar and a crimson lining, glowing orange embers along the hem, a golden belt, black boots'),
  ('Áo tế lửa', 'a golden flame shaped hair clasp at the ponytail, the black mask stays', 'a fire temple robe: a deep maroon robe with wide sleeves, black shoulder plates with golden edges, a round golden sun flame on the chest, a long black sash')],
 # Đan Hà: chín lần bỏng, đi qua biển lửa, đứng đầu phái
 'hoa_dai_dao_nu': [('Áo tập biển lửa', 'a simple red cord around the hair bun', 'a training outfit: a short white tunic with a burnt black hem, bandaged forearms, a red sash, black trousers, black shoes'),
  ('Áo đệ tử Phượng Hoàng', 'a thin golden ring band on the forehead', 'a short orange red jacket with black edges and long sleeves, brown leather bracers, a split black skirt over black trousers, red boots'),
  ('Giáp vảy đỏ', 'one red feather behind the hair bun with a golden clasp', 'bright red scale armour with golden edges on the chest, the shoulders and the hips, a black high collar, black trousers, red and gold boots, no cape'),
  ('Áo múa đao', 'a golden hairpin with a long red tassel', 'a wine red battle dress with long sleeves and an orange flame hem over black trousers, golden bracelets, a very long narrow golden sash'),
  ('Áo lửa đêm', 'a small golden phoenix head hair crown', 'a long black commander coat with blazing orange flames rising from the hem, a high collar, golden buttons and a golden belt, dark red trousers, black boots')],
 # Nhật Sa: dẫn đoàn buôn lạc đà qua Hoàng Sa
 'hoa_tieu4': [('Áo theo lạc đà', 'a small golden pin at the hair bun', 'a caravan girl outfit: a sand beige tunic, a thick sand yellow scarf around the neck, a striped red and cream sash, brown trousers, sandals'),
  ('Áo chợ phiên', 'a red and white patterned cloth tied over the top of the hair', 'a short brown vest with colourful embroidery over a white long sleeved shirt, wide orange trousers gathered at the ankles, brown boots'),
  ('Giáp đồng vàng', 'a row of small golden coins on a red cord across the forehead', 'light armour of round golden plates sewn on a dark red leather jacket with long sleeves, a belt with leather pouches, dark brown wide trousers, boots'),
  ('Áo ốc đảo', 'a turquoise jewel hairpin with a short golden chain', 'an oasis outfit: a long turquoise green tunic with golden palm leaves along the hem, a golden belt, wide white trousers gathered at the ankles, golden shoes'),
  ('Áo đêm sa mạc', 'a golden sun hairpin with a short deep purple veil at the back of the head', 'a deep purple jacket with small golden stars and long sleeves, wide trousers with golden sand dune lines, a golden belt with a long orange sash, golden boots')],
 # Nghiêm Thạch: mỗi ngày bổ một nhát, lính Trường Thành
 'tho_riu': [('Áo bổ đá', 'a straw rope around the root of the ponytail', 'a stone cutter outfit: a rough brown tunic with short sleeves, a hemp belt, grey trousers covered with stone dust, leg wraps, cloth shoes'),
  ('Áo lính cũ', 'a clay red cloth band around the forehead', 'an old wall soldier coat: a worn ochre padded coat to the knees with a dark leather strap across the chest and grey cloth patches, brown boots'),
  ('Giáp phiến đá', 'a grey iron forehead guard', 'heavy armour made of thick grey stone slabs tied with ropes on the shoulders, the chest and the forearms over a brown tunic, dark trousers, boots'),
  ('Áo thổ cẩm', 'a bronze ring around the ponytail with one brown eagle feather', 'a highland chief outfit: a dark indigo vest with red and yellow woven zigzag bands, broad bronze arm rings, a long woven brocade waist cloth, dark trousers, boots'),
  ('Giáp trống đồng', 'a bronze head band with a small round star disc', 'bronze armour with a very big round bronze drum face with a star and rings on the chest, round bronze shoulder plates with ring patterns, dark green cloth, long dark green trousers, boots')],
 # Cao Tịch: sáu năm gảy đàn ngược gió
 'tho_dan_nam': [('Áo học trò', 'a plain wooden hairpin through the bun', 'a poor student robe: a plain pale tan robe with rolled sleeves, a brown cloth belt, bandaged fingers, cloth shoes, no fur'),
  ('Áo chăn cừu', 'a brown cloth strip around the bun', 'a thick sheepskin vest with curly white wool edges over a long brown robe, a rope belt, wool boots'),
  ('Giáp dây đàn', 'a dark iron hairpin with two torn white cloth strips', 'a signal keeper armour: a dark brown leather breastplate with seven golden strings stretched across it, bronze forearm guards, a long cream robe below, torn white cloth strips flying from the back'),
  ('Áo vách núi', 'a green jade ring crown around the bun', 'a moon white robe with wide sleeves and black ink painted cliffs and pine trees along the hem, a black belt with silver, no fur'),
  ('Áo giông gió', 'a small golden hair crown shaped like a mountain', 'a dark slate grey robe with white wind lines under a long sleeveless black overcoat with golden edges, a golden belt with long hanging strings')],
 # Kiều Mãn: đồng cỏ chăn thả, hội vật mùa gặt, giữ cổng Trường Thành
 'tho_riu_nu': [('Áo chăn bò', 'a plain yellow cloth around the hair bun', 'a cow herder outfit: a short brown vest over a cream long sleeved shirt, a straw rope belt, rolled dark trousers, sandals'),
  ('Áo hội mùa', 'a red and white checked scarf tied around the head', 'a harvest festival outfit: a short bright red jacket with yellow edges, a black apron with colourful embroidery, wide brown trousers, cloth shoes'),
  ('Giáp cổng thành', 'a dark iron forehead guard with round studs', 'gate keeper armour: a chest plate and square shoulder plates made of thick wooden planks with iron bands and big iron nails, a red brown tunic, dark trousers, heavy boots'),
  ('Áo ruộng bậc thang', 'a slim green and gold ring band around the hair bun', 'a knee long coat with curved green and golden stripes like rice terraces on a hill, a broad brown leather belt, cream trousers, brown boots'),
  ('Giáp đinh đồng', 'a bronze hair crown with two small round bells', 'heavy dark red brown leather armour covered with big round bronze studs, massive bronze shoulder caps, a wide bronze belt plate, dark trousers, thick bronze boots')],
 # Phù Dao: gõ chum ở chợ gốm, bướm vàng
 'tho_dan_nu': [('Áo chợ gốm', 'two wooden chopsticks through the hair bun', 'a pottery market girl outfit: a short terracotta orange jacket with cream collar, a long cream skirt, a brown apron with clay stains'),
  ('Áo hoa lam', 'a small blue and white porcelain flower pin', 'a white dress painted like blue and white porcelain: blue flowers and vines along the hem, the collar and the sleeves, a deep blue sash'),
  ('Giáp men ngọc', 'a golden comb with a jade green stone', 'light armour of smooth jade green glazed ceramic plates with golden repaired cracks on the chest and the shoulders over a long cream dress'),
  ('Áo bướm đêm', 'one golden butterfly hairpin with two thin golden tassels', 'a wine red silk gown with wide sleeves and golden butterflies flying up from the hem, a wide golden sash, a black inner collar'),
  ('Áo hoàng hôn', 'a pale yellow silk flower with one long bead tassel', 'a sunset gown: a skirt that fades from bright orange to deep purple at the hem, a cream bodice with a high collar, wide sleeves with thin golden wave lines, a purple sash')],
}
# vẽ lại sau khi soi: (người, bậc) -> (mũ, áo); hình là bản seed 6
SUA = {
 ('moc_gay_nam', 5): ('a golden hairpin with a small gourd shaped jade bead through the bun', 'a deep moss green long coat with wide sleeves and cream cuffs, a belt full of small golden medicine pouches, a small brown gourd, wooden beads'),
 ('thuy_truong_nu', 1): ('two small white shells at the hair bun', 'a seaside village hanfu: a pale lavender blue cross collar long dress closed up to the neck, narrow sleeves, a white rope sash with small shells'),
 ('thuy_truong_nu', 2): ('a small round silver disc pin at the hair bun', 'a cream cross collar hanfu closed up to the neck with wide long sleeves, the hem of the long skirt turns into deep blue waves with white foam, a blue sash'),
 ('thuy_truong_nu', 3): ('a thin silver forehead chain with one round pearl', 'a deep teal cross collar hanfu closed up to the neck, one flat breastplate of small overlapping white mother of pearl shell scales, round shell shoulder plates, white wide sleeves'),
 ('hoa_dai_dao', 3): ('a black iron forehead plate', 'coal black iron plate armour with many bright glowing orange lava cracks on the chest, the shoulders and the arms, a scarlet waist cloth, black trousers, black shin guards'),
 ('tho_riu', 3): ('a sand coloured cloth band with one round stone', 'heavy armour made of thick pale yellow sandstone bricks tied with brown ropes on the shoulders, the chest and the forearms over a dark green tunic, a rope belt, brown trousers, boots'),
 ('moc_cung', 4): ('a brown leather band with a small golden leaf in front', 'a knee long cross collar robe of light brown deer skin with white spots along the hem and dark brown edges, a broad leather belt with a golden leaf buckle, green inner collar, leather bracers, both hands visible'),
 ('moc_cung_nu', 4): ('two deep blue kingfisher feathers at the ponytail, no head band', 'a kingfisher outfit: a deep teal blue short cross collar jacket with feather shaped sleeve edges, a thin orange sash, a knee long dark blue skirt with teal feather hem, white leggings, dark blue boots'),
 ('hoa_tieu4', 2): ('a saffron yellow cloth tied over the top of the hair with a row of tiny golden coins', 'a dark brown vest with turquoise embroidery over a white long sleeved shirt, wide orange trousers gathered at the ankles, brown boots'),
 ('thuy_quat', 4): ('a pink lotus bud and one small green leaf at the hair bun', 'a lotus pond hanfu: a pale pink cross collar top closed up to the neck with long wide sleeves, a high waisted soft green skirt like a lotus leaf with pink petals along the hem, a teal sash'),
 ('thuy_quat_nam', 3): ('a plain dark blue cloth band around the forehead', 'a grey shark skin armour vest with silver edges and a necklace of small white shark teeth, white sleeves tied with straps, a deep blue sash, dark trousers, boots'),
 ('hoa_dai_dao_nu', 5): ('a small golden phoenix head hair crown', 'a long black cross collar commander coat with a golden collar edge and blazing orange flames rising from the hem, plain black chest, a broad golden belt, dark red trousers, black boots'),
}
