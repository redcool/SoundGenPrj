#!/usr/bin/env python3
"""ace_render.py — 用 ACE Music V1 Flash 出一首歌，并统一成交付规格
用法:
  python ace_render.py --lyric <曲>_v1_bz_lyrics.txt --style "<英文五段式>" --seed N \
      --duration 280 --out-prefix <abs path 无扩展名> [--caption-mode clean|raw]

流程:
  1) 从**别字版**歌词生成 ACE 专用词（去掉 [Intro] 旁白块，避免 planner 加 spoken word；英文段标+常见字）
  2) 调 acemusic run（--whole-song 可选）出 FLAC
  3) ffmpeg → 192k / 48kHz / 立体声 MP3，loudnorm -15 LUFS
  4) 打印产物路径与时长
"""
import argparse, os, re, subprocess, sys

ACE_HOME = r"H:\AI\acemusic"
ACE_EXE = os.path.join(ACE_HOME, "acemusic.exe")
FFMPEG = r"H:\Program Files\ffmpeg\bin\ffmpeg.exe"
FFPROBE = r"H:\Program Files\ffmpeg\bin\ffprobe.exe"

CLEAN_CAPTION_SUFFIX = (" Mandarin Chinese rock song, clean studio production, clear vocal up front, "
                        "balanced mix, no noise. One male lead singer only, natural chest voice, "
                        "no shouting, no screaming, no backing vocals, no ad-libs, no narration.")

def strip_intro(text: str) -> str:
    blocks = re.split(r"(?m)^(?=\[[^\]]+\]$)", text)
    kept = [b for b in blocks if not b.strip().startswith("[Intro]")]
    out = "".join(kept)
    out = re.sub(r"\n{3,}", "\n\n", out).strip()
    return out + "\n"

def dur_of(path):
    r = subprocess.run([FFPROBE, "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=noprint_wrappers=1:nokey=1", path],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--lyric", required=True, help="别字版歌词（_v1_bz_lyrics.txt，英文段标+常见字）")
    p.add_argument("--style", required=True, help="英文风格描述（五段式）")
    p.add_argument("--seed", type=int, default=-1)
    p.add_argument("--duration", type=int, default=280)
    p.add_argument("--out-prefix", required=True, help="输出前缀（绝对路径，无扩展名）")
    p.add_argument("--whole-song", action="store_true", help="一次性整曲渲染（默认流式）")
    p.add_argument("--caption-mode", default="clean", choices=["clean", "raw"])
    a = p.parse_args()

    # 1) ACE 专用词：去 [Intro]
    src = a.lyric
    if src.endswith("_lyric.txt"):
        cand = src[:-len("_lyric.txt")] + "_v1_bz_lyrics.txt"
        if os.path.exists(cand):
            src = cand
    ace_lyrics = os.path.splitext(src)[0] + "_ace_lyrics.txt"
    text = open(src, encoding="utf-8").read()
    open(ace_lyrics, "w", encoding="utf-8").write(strip_intro(text))

    # 2) 组装 caption
    caption = a.style.rstrip(" .") + "."
    if a.caption_mode == "clean":
        caption += CLEAN_CAPTION_SUFFIX

    flac = a.out_prefix + ".flac"
    env = dict(os.environ)
    env["ACEMUSIC_HOME"] = ACE_HOME
    env["PATH"] = os.path.join(ACE_HOME, "bin") + os.pathsep + env.get("PATH", "")
    cmd = [ACE_EXE, "run", caption, "--lyrics-file", ace_lyrics,
           "--duration", str(a.duration), "--seed", str(a.seed), "-o", flac]
    if a.whole_song:
        cmd.append("--whole-song")
    print("RUN:", " ".join(cmd[:4]), "...")
    subprocess.run(cmd, check=True)

    # 3) 转 MP3 192k + 响度归一
    mp3 = a.out_prefix + ".mp3"
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-i", flac,
                    "-af", "loudnorm=I=-15:TP=-1.0:LRA=11",
                    "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000", mp3], check=True)

    d = dur_of(mp3)
    print("OK %s  %d:%02d  %.2f MB" % (mp3, int(d // 60), round(d % 60), os.path.getsize(mp3) / 1048576))

if __name__ == "__main__":
    main()