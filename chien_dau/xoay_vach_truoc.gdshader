shader_type spatial;
// Vách xoáy nước, nửa truoc (chien_dau/xoay_nuoc.gd). Hai nửa vẽ riêng để quái và người nằm đúng ở giữa.
render_mode unshaded, cull_back, depth_draw_never;

#include "res://chien_dau/xoay_vach.gdshaderinc"
