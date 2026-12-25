# Nén video AVI (Godot --write-movie) thành MP4 H.264 bằng bộ nén có sẵn của Windows, không cần ffmpeg.
# powershell -ExecutionPolicy Bypass -File tools/nen_video.ps1 <vao.avi> <ra.mp4> [kbps] [rong] [cao] [fps]
param([string]$Vao, [string]$Ra, [int]$Kbps = 14000, [int]$Rong = 1920, [int]$Cao = 1080, [int]$Fps = 30)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null = [Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime]
$null = [Windows.Storage.StorageFolder, Windows.Storage, ContentType = WindowsRuntime]
$null = [Windows.Media.Transcoding.MediaTranscoder, Windows.Media.Transcoding, ContentType = WindowsRuntime]
$null = [Windows.Media.Transcoding.PrepareTranscodeResult, Windows.Media.Transcoding, ContentType = WindowsRuntime]
$null = [Windows.Media.MediaProperties.MediaEncodingProfile, Windows.Media.MediaProperties, ContentType = WindowsRuntime]
$mt = [System.WindowsRuntimeSystemExtensions].GetMethods()
$opGen = ($mt | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
$actProg = ($mt | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncActionWithProgress`1' })[0]
function Wait-Op($op, $kieu) { $t = $opGen.MakeGenericMethod($kieu).Invoke($null, @($op)); $t.Wait(); $t.Result }
$Vao = [IO.Path]::GetFullPath($Vao); $Ra = [IO.Path]::GetFullPath($Ra)
$v = Wait-Op ([Windows.Storage.StorageFile]::GetFileFromPathAsync($Vao)) ([Windows.Storage.StorageFile])
$tm = Wait-Op ([Windows.Storage.StorageFolder]::GetFolderFromPathAsync((Split-Path $Ra))) ([Windows.Storage.StorageFolder])
$r = Wait-Op ($tm.CreateFileAsync((Split-Path $Ra -Leaf), [Windows.Storage.CreationCollisionOption]::ReplaceExisting)) ([Windows.Storage.StorageFile])
$p = [Windows.Media.MediaProperties.MediaEncodingProfile]::CreateMp4([Windows.Media.MediaProperties.VideoEncodingQuality]::HD1080p)
$p.Audio = $null
$p.Video.Width = $Rong; $p.Video.Height = $Cao; $p.Video.Bitrate = $Kbps * 1000
$p.Video.FrameRate.Numerator = $Fps; $p.Video.FrameRate.Denominator = 1
$tr = New-Object Windows.Media.Transcoding.MediaTranscoder
$tr.HardwareAccelerationEnabled = $true
$c = Wait-Op ($tr.PrepareFileTranscodeAsync($v, $r, $p)) ([Windows.Media.Transcoding.PrepareTranscodeResult])
if (-not $c.CanTranscode) { Write-Output "KHONG NEN DUOC: $($c.FailureReason)"; exit 1 }
$t = $actProg.MakeGenericMethod([double]).Invoke($null, @($c.TranscodeAsync())); $t.Wait()
"NEN {0} {1:N1} MB" -f (Split-Path $Ra -Leaf), ((Get-Item $Ra).Length / 1MB)
