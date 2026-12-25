# Lấy vài khung từ MP4 ra ảnh để soi, và in độ dài. powershell -File tools/xem_khung_video.ps1 <video.mp4> <đầu tên ảnh ra> [số khung]
param([string]$Vao, [string]$Ra, [int]$So = 9)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null = [Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime]
$null = [Windows.Media.Editing.MediaClip, Windows.Media.Editing, ContentType = WindowsRuntime]
$null = [Windows.Media.Editing.MediaComposition, Windows.Media.Editing, ContentType = WindowsRuntime]
$null = [Windows.Graphics.Imaging.ImageStream, Windows.Graphics.Imaging, ContentType = WindowsRuntime]
$opGen = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function Wait-Op($op, $kieu) { $t = $opGen.MakeGenericMethod($kieu).Invoke($null, @($op)); $t.Wait(); $t.Result }
$f = Wait-Op ([Windows.Storage.StorageFile]::GetFileFromPathAsync([IO.Path]::GetFullPath($Vao))) ([Windows.Storage.StorageFile])
$c = Wait-Op ([Windows.Media.Editing.MediaClip]::CreateFromFileAsync($f)) ([Windows.Media.Editing.MediaClip])
$m = New-Object Windows.Media.Editing.MediaComposition; $null = [System.Collections.Generic.ICollection[Windows.Media.Editing.MediaClip]].GetMethod('Add').Invoke($m.Clips, @($c))
$dai = $c.OriginalDuration.TotalSeconds; $vp = $c.GetVideoEncodingProperties()
"{0} {1:N1} giay {2}x{3}" -f (Split-Path $Vao -Leaf), $dai, $vp.Width, $vp.Height
for ($i = 0; $i -lt $So; $i++) {
  $a = Wait-Op ($m.GetThumbnailAsync([TimeSpan]::FromSeconds($dai * ($i + .35) / $So), 640, 360, [Windows.Media.Editing.VideoFramePrecision]::NearestFrame)) ([Windows.Graphics.Imaging.ImageStream])
  $s = [System.IO.WindowsRuntimeStreamExtensions]::AsStreamForRead($a); $o = [IO.File]::Create("$Ra$i.png"); $s.CopyTo($o); $o.Close()
}
