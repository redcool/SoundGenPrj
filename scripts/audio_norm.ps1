# 音频标准化：mp3 → 192kbps/48kHz（不保留 128k 备份）；flac → 32bit float WAV 母带 + 192k mp3
param([string]$Path, [switch]$Force)
$ff='H:\Program Files\ffmpeg\bin\ffmpeg.exe'
$fp='H:\Program Files\ffmpeg\bin\ffprobe.exe'
if(-not (Test-Path -LiteralPath $Path)){ throw "not found: $Path" }
$dir=Split-Path -Parent $Path; $base=[IO.Path]::GetFileNameWithoutExtension($Path)
if($Path -match '\.flac$'){
  $wav=Join-Path $dir ($base+'_master32.wav')
  & $ff -y -loglevel error -i $Path -c:a pcm_f32le -ar 48000 $wav
  $mp3=Join-Path $dir ($base+'_192k.mp3')
  & $ff -y -loglevel error -i $Path -b:a 192k -ar 48000 $mp3
  Write-Output ('OK master32='+$wav+' mp3='+$mp3)
} else {
  $br = & $fp -v error -select_streams a:0 -show_entries stream=bit_rate -of default=noprint_wrappers=1:nokey=1 $Path
  try { $kb = [int]([double]$br / 1000) } catch { $kb = 0 }
  if($kb -eq 192){
    Write-Output ('OK 192k (already): '+$Path)
  } else {
    $tmp=Join-Path $dir ($base+'.tmp192.mp3')
    & $ff -y -loglevel error -i $Path -b:a 192k -ar 48000 $tmp
    Move-Item -LiteralPath $tmp -Destination $Path -Force
    Write-Output ('OK 192k: '+$Path)
  }
}
