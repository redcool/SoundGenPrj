# ACE Music V1 Flash 使用与存储说明（本机）

> **2026-12-17 最新状态：ACE Music 已并入 YuE2-Studio 6.0**。独立版 `H:\AI\acemusic`（acemusic.exe + 模型 13.49GB）已于 12-16 删除；现在 ACE Music V1 Flash 作为 YuE2-Studio 6.0 内置模型家族（recipes family=`ace_music`，引擎 acemusic-cpp / hotstep / audio.cpp）。模型目录：`H:\AI\YuE2-Studio-6.0.0-portable-windows-x64\data\native-music-runtimes\models\recipes\ace-music-native\`（decoder F32 0.67GB 已完成；dit-BF16.part 5.49GB、lm-BF16.part 3.65GB 下载中，19:20 仍在写；旧 Q8_0 .part 残留）。运行时：`data\native-music-runtimes\runtime\recipe-acemusic-cpp-8f5717dc-windows-x86_64-cuda13\`。调用：Studio 桌面端打开时 `POST http://127.0.0.1:8791/v1/music/jobs`，`music_source: {kind:"native", engine:"acemusic-cpp", model:"acemusic-flash-bf16"}`（或 hotstep/audio.cpp 变体），`GET /v1/music/jobs/{id}` 取 `song.audio_path`。**词稿请用别字版**（英文段标+多音字按读音）。截至 12-17 晚 recipes ready=0/10（尚未下完）。以下为 12-14/12-16 的历史记录。


> **2026-12-16 已清理**：用户决定之后全部工作用 YuE2-Studio 6.0.0；ACE 本体（models/runtime/bin/exe，17.97GB）已从 `H:\AI\acemusic` 删除；uv/hf 公共缓存已迁至 `H:\AI\uv-cache`（37.74GB，C 盘 junction 保留）与 `H:\AI\hf-cache`（0.39GB）。本文仅作历史记录。

> 2026-12-14 迁移完成：C 盘占用从 **42.6GB → 0GB**（C 可用 29.7 → 65.7GB）。

## 一、安装位置（全部在 H 盘）

```
H:\AI\acemusic\
├─ acemusic.exe          程序（9.3MB）
├─ bin\                  uv 0.13.15（setup 失败时手动补装）
├─ models\               13.49GB = lm 4.42 + dit 5.49 + decoder 0.67 + drafter 2.9
├─ runtime\              4.43GB  Python 3.13 + venv（原在 %LOCALAPPDATA%\acemusic\runtime）
├─ uv-cache\             37.74GB uv 包缓存（原在 %LOCALAPPDATA%\uv\cache）
└─ hf-cache\             0.39GB  HuggingFace 缓存（原在 %USERPROFILE%\.cache\huggingface）
```

## 二、C 盘只剩三个目录联接（Junction，不占空间）

| C 盘路径 | 指向 |
|---|---|
| `%LOCALAPPDATA%\acemusic\runtime` | `H:\AI\acemusic\runtime` |
| `%LOCALAPPDATA%\uv\cache` | `H:\AI\acemusic\uv-cache` |
| `%USERPROFILE%\.cache\huggingface` | `H:\AI\acemusic\hf-cache` |

> 联接的好处：程序内部的绝对路径仍然有效，**不需要改任何配置**；删除 H 盘对应目录会导致程序失效。

## 三、常用命令

```powershell
$env:ACEMUSIC_HOME='H:\AI\acemusic'
$env:PATH='H:\AI\acemusic\bin;' + $env:PATH

acemusic.exe hardware                        # 看本机推荐配置
acemusic.exe service start                   # 启动常驻服务（首次编译约 10 分钟，之后 1-2 分钟）
acemusic.exe run "<英文 style>" --lyrics-file <别字版>.txt --duration 280 --seed N -o out.flac
acemusic.exe list                            # 曲库
acemusic.exe show <id> --caption             # 看它自动生成的 plan（重要！）
acemusic.exe score <id> --score              # 导出 ABC 谱面
```

## 四、已知问题（2026-12-14 实测）

1. **planner 会自行加戏**：即使描述写 `no gang vocals / no screams / no ad-libs / no narration`，plan 仍会出现 `ad-libs like 'woo!' and 'yeah!'`、`theatrical grit`、`spoken-word section` → 这是听感「人声有噪音」的主因。
2. **CLI 无法覆盖 plan**：`run` 不暴露 steps/cfg/redo；HTTP `/api/sessions` 可传这些参数，但外部 POST 一律 failed（缺内部字段）。
3. **画质参数只在网页可用**：DiT 步数默认 15、cfg 1、末段重算 16 帧——网页「高级设置」里可调到 30-40 步。

## 五、与 YuE2 的分工结论

| | ACE Music | YuE2（Studio 3.7） |
|---|---|---|
| 咬字 | 更好 | 有错字 |
| 人声干净度 | 差（自动加 ad-lib/嘶喊） | **好** |
| 混音 | 偏薄、有接缝 | **饱满** |
| 速度 | **约 2 分钟/首** | 4-5 分钟/首 |
| 可控性 | 差 | **好（style 直接生效）** |

→ **主力仍用 YuE2**；ACE 用于咬字敏感、可容忍加花的实验曲目。