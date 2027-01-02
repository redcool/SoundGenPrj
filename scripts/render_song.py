#!/usr/bin/env python3
"""render_song.py — 一首歌一键渲染 + 入册
用法:
  python render_song.py --song "《循吏》_汉_约前60_黄霸" --engine yue2 --ab
  python render_song.py --song "..." --engine ace --ab --duration 260
  python render_song.py --song "..." --engine yue2 --ab --dry-run
  python render_song.py --song "..." --engine yue2 --album 义名之歌-汉-卷1 --no-deliver

流程:
  1) 检查正常版 / 别字版（缺失则 make_bz.py 生成）/ style / meta
  2) audit_lyrics.py 过审（word count/unique tags/official tags/polyphone）
  3) 引擎健康: yue2 → 8090 yue-server（不在则 ensure_yue.ps1 自启）; ace/music3 → Studio 6.0 API 8791
  4) 渲染 A/B（yue2: yue_render.py；ace/music3: Studio /v1/music/jobs）
  5) 标准化 192kbps/48k mp3（yue_render 已做；Studio 结果用 ffmpeg 转）
  6) 入册: albums/<卷>/歌曲/ 只放 192k mp3；歌词四件套进 albums/<卷>/歌词/
  7) 更新专辑信息对应曲目状态；写 logs/render_log.jsonl
"""
import argparse, json, os, re, shutil, socket, subprocess, sys, time, urllib.request, urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG_PATH = os.path.join(ROOT, "config", "engines.json")
CFG = json.load(open(CFG_PATH, encoding="utf-8"))
LYR = CFG.get("lyrics_dir") or os.path.join(ROOT, "input", "lyrics", "history-rock")
OUT = CFG.get("output_dir") or os.path.join(ROOT, "output", "history-rock")
ALB = CFG.get("albums_dir") or os.path.join(ROOT, "albums")
PY = CFG.get("python") or sys.executable
FFMPEG = CFG.get("ffmpeg", "ffmpeg")
FFPROBE = CFG.get("ffprobe", "ffprobe")

CLEAN_SUFFIX = (" Mandarin Chinese rock song, clean studio production, clear vocal up front, "
                "balanced mix, no noise. One lead vocalist only, natural voice, "
                "no shouting, no screaming, no backing vocals, no ad-libs, no narration.")

def log(*a):
    print(*a, flush=True)

def run(cmd, **kw):
    log("$", " ".join(str(c) for c in cmd))
    return subprocess.run(cmd, **kw)

def http_json(url, payload=None, timeout=30):
    data = None
    if payload is not None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "ignore"))

def probe_duration(path):
    r = subprocess.run([FFPROBE, "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=noprint_wrappers=1:nokey=1", path],
                       capture_output=True, text=True)
    try: return float(r.stdout.strip())
    except Exception: return 0.0

def probe_bitrate_kbps(path):
    r = subprocess.run([FFPROBE, "-v", "error", "-select_streams", "a:0",
                        "-show_entries", "stream=bit_rate", "-of", "default=noprint_wrappers=1:nokey=1", path],
                       capture_output=True, text=True)
    try: return round(int(r.stdout.strip()) / 1000)
    except Exception: return 0

def mmss(sec):
    total = int(round(float(sec or 0)))
    return "%d:%02d" % (total // 60, total % 60)

def parse_style(path):
    lines = open(path, encoding="utf-8").read().splitlines()
    styles, cur = {}, None
    for ln in lines:
        s = ln.strip()
        if s.startswith("##"):
            m = re.search(r"([AB])", s)
            cur = m.group(1) if m else None
            if cur: styles.setdefault(cur, [])
            continue
        if not s or s.startswith("#") or s.startswith(">"):
            continue
        if cur:
            styles[cur].append(s)
    styles = {k: " ".join(v).strip() for k, v in styles.items() if v}
    if not styles:
        for ln in lines:
            s = ln.strip()
            if s and not s.startswith("#"):
                styles["A"] = s
                break
    return styles

def strip_intro(text):
    blocks = re.split(r"(?m)^(?=\[[^\]]+\]$)", text)
    kept = [b for b in blocks if not b.strip().startswith("[Intro]")]
    out = "".join(kept)
    out = re.sub(r"\n{3,}", "\n\n", out).strip()
    return out + "\n"

def _port_open(port):
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=2):
            return True
    except Exception:
        return False

def ensure_yue():
    port = int(CFG["yue2"]["port"])
    base = "http://127.0.0.1:%d/" % port
    if _port_open(port):
        log("YuE2 engine: UP (already) " + base)
        return
    log("YuE2 engine down → run ensure_yue.ps1")
    run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
         os.path.join(ROOT, "scripts", "ensure_yue.ps1")], check=False)
    for _ in range(60):
        time.sleep(3)
        if _port_open(port):
            log("YuE2 engine: UP " + base)
            return
    raise SystemExit("YuE2 engine 无法启动（检查 ensure_yue.ps1）")

def ace_ready_profile():
    api = CFG["ace"]["api"]
    try:
        r = http_json(api + "/v1/music/recipes", timeout=10)
    except Exception as e:
        raise SystemExit("Studio 6.0 API 未启动（%s）：请先打开 YuE2-Studio.exe。%s" % (api, e))
    profs = r.get("profiles", [])
    ready = [p for p in profs if p.get("ready")]
    if not ready:
        raise SystemExit("ACE Music 模型未就绪：recipes ready 0/%d（模型还在下载，等下载完或先在 Studio 里下完 ACE Music）" % len(profs))
    want_engine = CFG["ace"].get("engine")
    want_model = CFG["ace"].get("model")
    for p in ready:
        if p.get("engine") == want_engine and p.get("model") == want_model:
            return p
    for p in ready:
        if p.get("engine") == want_engine:
            return p
    return ready[0]

def render_yue2(song, bz, style, seed, prefix):
    script = os.path.join(ROOT, "scripts", "yue_render.py")
    r = run([PY, script, "--lyrics", bz, "--style", style, "--seed", str(seed),
             "--out-prefix", prefix], check=False)
    mp3 = prefix + ".mp3"
    if r.returncode != 0 or not os.path.exists(mp3):
        raise SystemExit("yue_render 失败: " + song)
    if probe_bitrate_kbps(mp3) != 192:
        run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
             os.path.join(ROOT, "scripts", "audio_norm.ps1"), "-Path", mp3], check=False)
    return mp3

def studio_job(api, body, timeout=900):
    job = http_json(api + "/v1/music/jobs", body, timeout=60)
    jid = job.get("id")
    log("Studio job:", jid, "status=", job.get("status"))
    t0 = time.time()
    while time.time() - t0 < timeout:
        time.sleep(8)
        try:
            j = http_json(api + "/v1/music/jobs/" + jid, timeout=20)
        except Exception as e:
            log("poll err", e); continue
        st = j.get("status")
        if st in ("completed", "failed", "cancelled"):
            return j
        if time.time() - t0 % 60 < 8:
            log("  %.0fs %s %s" % (time.time() - t0, st, j.get("phase")))
    raise SystemExit("Studio job timeout: " + jid)

def audio_from_job(j):
    s = j.get("song")
    if isinstance(s, dict):
        inner = s.get("song") if isinstance(s.get("song"), dict) else s
        if inner.get("audio_path"): return inner["audio_path"]
    songs = j.get("songs") or []
    if songs:
        inner = songs[0].get("song") if isinstance(songs[0].get("song"), dict) else songs[0]
        if inner.get("audio_path"): return inner["audio_path"]
    return None

def render_studio(engine, song, bz, style, seed, prefix, duration):
    api = CFG[engine]["api"]
    lyrics = strip_intro(open(bz, encoding="utf-8").read())
    if duration is None:
        body_chars = len(re.sub(r"\s+", "", re.sub(r"\[[^\]]*\]", "", lyrics)))
        duration = max(240, int(body_chars / 2.0) + 30)
    if engine == "ace":
        p = ace_ready_profile()
        ms = p.get("music_source") or {"kind": "native", "engine": p.get("engine"), "model": p.get("model")}
        caption = style.rstrip(" .") + "." + CLEAN_SUFFIX
    else:
        ms = {"kind": "native", "engine": CFG["music3"]["engine"], "model": CFG["music3"]["model"]}
        caption = style
    body = {
        "title": song,
        "style": caption,
        "lyrics": lyrics,
        "music_source": ms,
        "duration_seconds": int(duration),
        "seed": int(seed),
        "client_ref": "render_song_%s_%s_%d" % (engine, re.sub(r"[^A-Za-z0-9]", "_", prefix[-30:]), seed),
    }
    j = studio_job(api, body)
    if j.get("status") != "completed":
        raise SystemExit("Studio job failed: " + str(j.get("message"))[:300])
    ap = audio_from_job(j)
    if not ap or not os.path.exists(ap):
        raise SystemExit("Studio job completed but audio_path missing: " + str(ap))
    flac = prefix + ".flac"
    shutil.copyfile(ap, flac)
    mp3 = prefix + ".mp3"
    run([FFMPEG, "-y", "-loglevel", "error", "-i", flac,
         "-af", "loudnorm=I=-15:TP=-1.0:LRA=11",
         "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000", mp3], check=True)
    return mp3

def song_title(song):
    return song.split("_")[0].strip("《》")

def find_album(song, hint):
    if hint:
        p = os.path.join(ALB, hint)
        return p if os.path.isdir(p) else None
    title = song_title(song)
    for d in sorted(os.listdir(ALB)):
        ap = os.path.join(ALB, d)
        info = os.path.join(ap, "专辑信息.md")
        if not os.path.isfile(info):
            continue
        t = open(info, encoding="utf-8").read()
        if re.search(r"(?m)^\|[^|\n]*\|\s*" + re.escape(title) + r"\s*\|", t):
            return ap
    return None

def update_album_info(album_dir, song, engine_label, durA, durB):
    info = os.path.join(album_dir, "专辑信息.md")
    if not os.path.isfile(info):
        return False
    title = song_title(song)
    lines = open(info, encoding="utf-8").read().splitlines()
    add = "%s A/B %s/%s" % (engine_label, mmss(durA), mmss(durB))
    for i, ln in enumerate(lines):
        if not ln.strip().startswith("|"):
            continue
        cells = ln.split("|")
        if not any(c.strip().strip("*") == title for c in cells):
            continue
        # 状态是最后一个非空单元格
        idx = len(cells) - 1
        if cells[idx].strip() == "":
            idx -= 1
        while idx > 0 and cells[idx].strip() == "":
            idx -= 1
        cur = cells[idx].strip()
        core = cur.strip("*").strip()
        if "✅" in core:
            core = re.sub(r"[；;]?\s*(ACE|YuE2|Music3)[^；;]*待补[^；;]*", "", core).strip("；; ")
            pat = engine_label + r" A/B [0-9]+:[0-9]+/[0-9]+:[0-9]+"
            if re.search(pat, core):
                core = re.sub(pat, add, core)
            elif engine_label not in core:
                core = core + " + " + add
            newcell = "**" + core + "**"
        else:
            newcell = "**✅ " + add + "**"
        cells[idx] = " " + newcell + " "
        lines[i] = "|".join(cells)
        open(info, "w", encoding="utf-8").write("\n".join(lines) + "\n")
        return True
    return False

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--song", required=True, help="曲目前缀，如 《循吏》_汉_约前60_黄霸")
    ap.add_argument("--engine", default="yue2", choices=["yue2", "ace", "music3"])
    ap.add_argument("--ab", action="store_true", help="A/B 双抽（默认只出 A）")
    ap.add_argument("--seed", type=int, default=None, help="A 的 seed；B = seed+1；缺省自动生成")
    ap.add_argument("--duration", type=int, default=None, help="ACE/Music3 目标秒数（默认按歌词长度自动估算）")
    ap.add_argument("--album", default=None, help="专辑目录名（缺省自动按曲名匹配）")
    ap.add_argument("--version", default="v1", help="版本前缀（默认 v1）")
    ap.add_argument("--no-deliver", action="store_true")
    ap.add_argument("--no-info-update", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    song = a.song
    stem = os.path.join(LYR, song)
    lyric = stem + "_lyric.txt"
    bz = stem + (CFG[a.engine].get("lyrics_suffix") or "_v1_bz_lyrics.txt")
    stylef = stem + "_style.txt"
    meta = stem + "_meta.md"
    for f in (lyric, stylef):
        if not os.path.isfile(f):
            raise SystemExit("缺文件: " + f)
    if not os.path.isfile(bz):
        log("别字版缺失 → make_bz.py 生成:", bz)
        run([PY, os.path.join(ROOT, "scripts", "make_bz.py"), lyric, bz], check=True)
    # 2) audit
    r = run([PY, os.path.join(ROOT, "scripts", "audit_lyrics.py"), lyric, bz], check=False)
    if r.returncode != 0:
        raise SystemExit("audit FAIL，先修词稿")
    # 3) style
    styles = parse_style(stylef)
    style_a = styles.get("A")
    style_b = styles.get("B") or styles.get("A")
    if not style_a:
        raise SystemExit("style 文件里找不到 A 卡")
    # 4) engines
    if a.engine == "yue2":
        ensure_yue()
    else:
        p = ace_ready_profile() if a.engine == "ace" else None
        if a.engine == "ace":
            log("ACE ready profile:", p.get("engine"), "/", p.get("model"))
        else:
            try:
                http_json(CFG["music3"]["api"] + "/v1/music/jobs", timeout=8)
            except Exception:
                raise SystemExit("Studio API 未启动（%s）" % CFG["music3"]["api"])
    seeds = []
    base_seed = a.seed if a.seed is not None else int(time.time()) % 800000 + 100000
    seeds = [base_seed, base_seed + 1]
    suffix = CFG[a.engine]["version_suffix"]
    plan = []
    for letter, style, seed in ([("a", style_a, seeds[0]), ("b", style_b, seeds[1])] if a.ab
                                else [("a", style_a, seeds[0])]):
        prefix = os.path.join(OUT, "%s_%s%s_%s" % (song, a.version, letter, suffix))
        plan.append((letter, prefix, seed, style))
    if a.dry_run:
        for letter, prefix, seed, style in plan:
            log("[dry] %s seed=%d → %s.mp3 | style=%s" % (letter, seed, prefix, style[:80]))
        al = find_album(song, a.album)
        log("[dry] album:", al)
        return
    # 5) render
    results = []
    for letter, prefix, seed, style in plan:
        if a.engine == "yue2":
            mp3 = render_yue2(song, bz, style, seed, prefix)
        else:
            mp3 = render_studio(a.engine, song, bz, style, seed, prefix, a.duration)
        dur = probe_duration(mp3)
        log("DONE %s %s %s seed=%d" % (song, letter, mmss(dur), seed))
        results.append({"letter": letter, "mp3": mp3, "prefix": prefix, "seed": seed, "dur": dur})
    # 6) deliver
    album_dir = find_album(song, a.album)
    if a.no_deliver:
        log("no-deliver: skip 入册")
    elif not album_dir:
        log("WARN: 找不到专辑目录（用 --album 指定）；跳过入册")
    else:
        sdir = os.path.join(album_dir, "歌曲"); os.makedirs(sdir, exist_ok=True)
        ldir = os.path.join(album_dir, "歌词"); os.makedirs(ldir, exist_ok=True)
        for res in results:
            dst = os.path.join(sdir, os.path.basename(res["mp3"]))
            shutil.copyfile(res["mp3"], dst)
        for src, dstname in ((lyric, song + "_lyric.txt"), (bz, song + "_别字_lyric.txt"),
                             (stylef, song + "_style.txt"), (meta, song + "_meta.md")):
            if os.path.isfile(src):
                shutil.copyfile(src, os.path.join(ldir, dstname))
        log("入册:", os.path.basename(album_dir))
        if not a.no_info_update:
            lbl = CFG[a.engine]["label"]
            durs = [x["dur"] for x in results]
            ok = update_album_info(album_dir, song, lbl, durs[0], durs[-1])
            log("专辑信息状态更新:", "OK" if ok else "未找到对应行")
    # 7) log
    logdir = os.path.join(ROOT, "logs"); os.makedirs(logdir, exist_ok=True)
    with open(os.path.join(logdir, "render_log.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"time": time.strftime("%Y-%m-%d %H:%M:%S"), "song": song,
                            "engine": a.engine, "results": results}, ensure_ascii=False) + "\n")
    log("ALL DONE:", song)

if __name__ == "__main__":
    main()