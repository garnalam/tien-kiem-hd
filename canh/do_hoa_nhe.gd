extends Node
## Đặt vào bản đồ nào thì bản đồ đó vẽ xóa phông, quầng sáng, bóng khe ở mức nhẹ (mắt gần như không thấy khác).
## Đây là cấu hình chung của máy vẽ, nên rời bản đồ thì trả lại đúng như trong project.godot.


func _enter_tree() -> void:
	RenderingServer.camera_attributes_set_dof_blur_bokeh_shape(RenderingServer.DOF_BOKEH_BOX)
	RenderingServer.camera_attributes_set_dof_blur_quality(RenderingServer.DOF_BLUR_QUALITY_LOW, false)
	RenderingServer.environment_glow_set_use_bicubic_upscale(false)
	RenderingServer.environment_set_ssao_quality(RenderingServer.ENV_SSAO_QUALITY_VERY_LOW, true, 0.5, 2, 50, 300)


func _exit_tree() -> void:
	var p := "rendering/camera/depth_of_field/depth_of_field_"
	RenderingServer.camera_attributes_set_dof_blur_bokeh_shape(_cu(p + "bokeh_shape"))
	RenderingServer.camera_attributes_set_dof_blur_quality(_cu(p + "bokeh_quality"), _cu(p + "use_jitter"))
	RenderingServer.environment_glow_set_use_bicubic_upscale(int(_cu("rendering/environment/glow/upscale_mode")) > 0)
	p = "rendering/environment/ssao/"
	RenderingServer.environment_set_ssao_quality(_cu(p + "quality"), _cu(p + "half_size"), _cu(p + "adaptive_target"), _cu(p + "blur_passes"), _cu(p + "fadeout_from"), _cu(p + "fadeout_to"))


func _cu(ten: String) -> Variant:
	return ProjectSettings.get_setting_with_override(ten)
