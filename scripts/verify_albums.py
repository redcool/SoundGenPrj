#!/usr/bin/env python3
"""verify_albums.py — 专辑校验
用法: python verify_albums.py [--skip-bitrate] [--write]
检查:
  1) 歌曲/ 只含 .mp3，且都是 192kbps
  2) 每首歌 YuE2 AB / ACE AB 覆盖情况（按文件名 _yue2|_studio / _ace 判断；A/B 看 _v1a/_v1b 等）
  3) 歌词/ 四件套齐全（_lyric.txt / _别字_lyric.txt / _style.txt / _meta.md）
"""
import argparse, os, re, subprocess, sys, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(ROOT, "config", "engines.json"), encoding="utf-8"))
ALB = CFG.get("albums_dir") or os.path.join(ROOT, "albums")
FP = CFG.get("ffprobe", "ffprobe")
NL = chr(10)
FENCE = chr(96) * 3

def bitrate_kbps(p):
    r = subprocess.run([FP, "-v", "error", "-select_streams", "a:0",
                        "-show_entries", "stream=bit_rate", "-of", "default=noprint_wrappers=1:nokey=1", p],
                       capture_output=True, text=True)
    try: return round(int(r.stdout.strip()) / 1000)
    except Exception: return 0

def split_song(base):
    m = re.search("_(v|n)[0-9A-Za-z]", base)
    if not m:
        return base, base
    return base[:m.start()], base[m.start():]

def engine_of(suffix):
    s = suffix.lower()
    if "ace" in s: return "ace"
    if "music3" in s: return "music3"
    if "yue2" in s or "studio" in s: return "yue2"
    return "other"

def ab_letter(suffix):
    m = re.search("_[vn][0-9]*([a-zA-Z])", suffix)
    if not m: return None
    l = m.group(1).lower()
    return l if l in ("a", "b") else None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-bitrate", action="store_true")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    out_lines = []
    issues_total = 0
    for alb in sorted(os.listdir(ALB)):
        ad = os.path.join(ALB, alb)
        sd = os.path.join(ad, "歌曲")
        if not os.path.isdir(sd):
            continue
        files = [f for f in os.listdir(sd) if os.path.isfile(os.path.join(sd, f))]
        mp3 = [f for f in files if f.lower().endswith(".mp3")]
        nonmp3 = [f for f in files if not f.lower().endswith(".mp3")]
        bad_rate = []
        if not a.skip_bitrate:
            for f in mp3:
                k = bitrate_kbps(os.path.join(sd, f))
                if k != 192:
                    bad_rate.append((f, k))
        groups = {}
        for f in mp3:
            base = f[:-4]
            sb, suf = split_song(base)
            eng = engine_of(suf)
            let = ab_letter(suf)
            g = groups.setdefault(sb, {})
            g.setdefault(eng, set())
            if let: g[eng].add(let)
        n_songs = len(groups)
        yue_ab = sum(1 for g in groups.values() if {"a", "b"} <= g.get("yue2", set()))
        ace_ab = sum(1 for g in groups.values() if {"a", "b"} <= g.get("ace", set()))
        miss_yue = [s for s, g in groups.items() if not ({"a", "b"} <= g.get("yue2", set()))]
        miss_ace = [s for s, g in groups.items() if not ({"a", "b"} <= g.get("ace", set()))]
        ldir = os.path.join(ad, "歌词")
        missing_q = []
        for s in groups:
            if not os.path.isdir(ldir):
                missing_q.append(s); continue
            need = [s + "_lyric.txt", s + "_别字_lyric.txt", s + "_style.txt", s + "_meta.md"]
            if not all(os.path.isfile(os.path.join(ldir, n)) for n in need):
                missing_q.append(s)
        out_lines.append("# %s" % alb)
        out_lines.append("  songs=%d  mp3=%d  non-mp3=%d  bad-bitrate=%d" % (n_songs, len(mp3), len(nonmp3), len(bad_rate)))
        out_lines.append("  YuE2 AB: %d/%d  %s" % (yue_ab, n_songs, ("缺: " + ", ".join(x.split("_")[0] for x in miss_yue)) if miss_yue else "OK"))
        out_lines.append("  ACE  AB: %d/%d  %s" % (ace_ab, n_songs, ("缺: " + ", ".join(x.split("_")[0] for x in miss_ace)) if miss_ace else "OK"))
        if missing_q:
            out_lines.append("  歌词四件套缺: %d 首 (%s)" % (len(missing_q), ", ".join(x.split("_")[0] for x in missing_q)))
        if bad_rate:
            out_lines.append("  非192k: " + ", ".join("%s(%dk)" % (f, k) for f, k in bad_rate[:8]))
        issues = len(bad_rate) + len(nonmp3) + len(missing_q)
        issues_total += issues
    text = NL.join(out_lines)
    print(text)
    print(NL + "== 汇总: issues=", issues_total)
    if a.write:
        p = os.path.join(ROOT, "docs", "专辑校验报告.md")
        with open(p, "w", encoding="utf-8") as f:
            f.write("# 专辑校验报告（verify_albums.py 自动生成）" + NL + NL + FENCE + NL + text + NL + FENCE + NL)
        print("written:", p)

if __name__ == "__main__":
    main()