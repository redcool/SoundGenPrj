# SESSION.md · 会话记忆（由 agent 维护，跨会话接力）

> 本文件记录工程当前状态、成品索引与用户偏好。新 agent 先读 `AGENTS.md` 再读本文件。

## 最近更新

- 2026-10-20（续4）：**卷型四轴确立（颂/判/述/传）**——`人物库.md` 新增《卷型四轴》表与《枭雄卷判定·三条全中》+写作纪律；`专辑制作规范.md` 新增 §0.6；专辑地图加入 **枭雄之歌-春秋-卷1**（候选 8 人：勾践/郑庄公/宋襄公/赵盾/伍子胥/智伯瑶/阖闾/专诸·要离，待开）与 **神话之歌-上古-卷1**（后羿/刑天/蚩尤，待开）；春秋.md 8 人条目已标「枭雄卷·待开」，结语与检索记录同步
- 2026-10-20（续3）：**春秋卷结构按用户口径重排**——取消『国君』独立章，改为每国 **正面人物 / 反面人物** 两块，块内按 **国君 → 臣 → 贵族 → 布衣** 四类排列（并加《阶级分类口径》表：国君=在位诸侯/篡位者，臣=卿相大夫家臣，贵族=公族公子世卿，布衣=士/平民/商人/隐者；兼身份者括注）；全卷 490 行、11 国 + 周王室全部统一体例
- 2026-10-20（续2）：**春秋卷补齐各诸侯国国君**（用户指正：初版只有人物、漏了国君）——12 国各加『一、国君』小节：君主世系 + 在位年 + 重点君主生平（齐桓公姜小白/晋文公重耳/楚庄王熊侣/秦穆公任好/宋襄公兹甫/郑庄公寤生/吴阖闾·夫差/越勾践/鲁隐公·昭公/卫懿公/陈灵公等）；全卷 370 行、国君 117 条 + 正 47 + 反 45
- 2026-10-20（续）：**《人物生平史料》春秋卷完成**（春秋.md，按诸侯国划分：周王室/鲁/齐/晋/楚/秦/宋/卫/郑/吴/越/陈蔡曹燕）——每国列正面人物+反面人物，并标注活动年代与『传说层/争议』；README 标题升级为《先秦（夏商周春秋）》、导航/世系速览同步
- 2026-10-20：**《人物生平史料》夏商周三卷完成**——docs/history-rock/人物生平史料/（README+夏朝+商朝+西周）：按王时代排序记王生平 + 正面人物 + 反面人物；世系经本地 web.search 核验，正史为骨/传说演义分层，衔接人物库与恶名卷
- 2026-10-17（楚辞系列·橘颂双版+心境映射落地）：**橘颂 v1 reggae 2:01（词稿 320 字过短·留档不交付）→ v2 扩词 520 字 3:27 完整收尾**（seed 834312，四件套）；**心境-曲风映射已入 风格配器库 §11 + 篇目档案速查表**（悲=art rock / 愤=金属工业 / 欢=reggae EDM）；渔父 v2 谈话式 4:16 ✅、山鬼 v1 谈话式 4:20（_outro 已补）
- 2026-10-21（诗经·周南 10 篇完成）：按《国风-目录》整类处理周南（关雎已有）——葛覃/卷耳/樛木/螽斯/桃夭/兔罝/芣苢/汉广/汝坟/麟之趾；原文维基文库不改，结构标签+复沓；yue_render 8091 不设时长上限、192k；时长 3:39-6:00，四件套入 01-风/歌曲/周南 + 歌词/周南；记录见 周南-生成记录.md
- 2026-10-21（诗经·召南/摽有梅）：按《国风-目录》处理第 2 小类召南；原文（维基文库）不改，6 遍/4 遍复沓成词；**双抽 v1a 硬摇滚 4:36 / v1b3 techno-trance 4:46**（192k，yue_render 8091，seed 834705/834707；v1b 5:19 长版与 v1b2 6:00 留档）；四件套+记录入 01-风
- 2026-10-21（诗经·关雎EDM+192k规范+蒹葭修复）：**交付码率改 192kbps**（歌曲生成规则/generate.py 默认/专辑文档同步；Studio 规范原已定 192）；**关雎 v2 EDM（techno-trance）4:25 / 192k**（yue_render.py · 8091 引擎 · seed 834704，无 duration 上限）；**蒹葭 v1a 重渲 v1a2 = 4:55 / 192k**（原 v1a 4:10 截断留档）；根因：手动 /synth 传 duration 上限会切歌，改用 yue_render.py（不传 duration，时长由歌词决定）
- 2026-10-21（诗经·蒹葭双抽）：**蒹葭 v1a 重金属 / v1b 工业电子 EDM 各 4:10**（Studio 引擎，seed 834702/834703，四件套+生成记录）；避开民谣弱项；双版词+结构标签；已归档 01-风 并更新专辑信息/文案/README
- 2026-10-21（诗经·风封面 v2）：风专辑封面再抽一版（ignis gpt-image，2048²+800²，v1 保留）→ albums/诗经/01-风/封面/诗经-风_专辑封面_v2.png
- 2026-10-21（诗经·三卷成册）：**按《诗经》体例拆为 风/雅/颂 三张专辑**（albums/诗经/01-风 02-雅 03-颂），各含 专辑信息.md + 六节体例 专辑文案.md + 文案/歌词/封面/歌曲；系列总册 albums/诗经/README.md（分卷地图/规范/状态）；ignis 生成 4 张中文封面（风/雅/颂专辑 + 关雎单曲，2048²+800²）；关雎 v1 4:40 归入 01-风（歌曲+双版词+生成记录）；风 160/雅 105/颂 40 三卷曲目规划入册
- 2026-10-21（诗经·关雎）：**已用 YuE2 Studio 引擎生成**（yue-server.exe；POST /synth + GET /job；模型 YuE2-3B-Q8 + VAE；seed 834701；280s）→ output/shijing/关雎_v1_metal_yue2.mp3 **4:40**，320k；结构 4 遍全诗+副歌 6 次；配器 电琵琶+古筝主奏/电吉他副奏/贝斯低音；卡片/记录入 albums/诗经/；记忆库无 studio 操作条目，本次为现场探测 API
- 2026-10-17（楚辞·歌词结构标签全量）：**52 个歌词文件全部加结构标签**（格式 `[段落 · 名 · 情绪 | 乐器 · BPM]`，如 `[Chorus · 长太息 · 悲恸/愤 | 全奏+齐唱 · 112bpm]`）；覆盖 国殇(标注+v1别字+易字+v2别字)、渔父、山鬼、橘颂(标注+v1/v2)、离骚乱曰、离骚(结构版/A/B)；标注版与别字版逐行同构；原文底本 史料/离骚*.md 保留无标签作行号锚点；规范 docs/楚辞/歌词结构标签规范.md + 系列总册创作纪律 §11；原件备份 tmp/backup-tags-20261017/
- 2026-10-17（楚辞·离骚结构部署）：**按用户版离骚-别字版.md 加段落结构**（心境弧驱动：Intro→Verse1身世(悲/自矜)→Verse2党人(愤)→Pre-Chorus迟暮(焦虑)→Chorus长太息(悲愤核心)→Verse3众女→Verse4退修(坚守)→Bridge女媭(温情)→Verse5陈词(审判)→Chorus升调回唱→Interlude神游(旷)→Verse6求女(怅惘)→Bridge2灵氛巫咸(神秘)→Verse7兰芷化茅(幻灭)→Verse8远逝(旷烈)→Chorus全奏→Outro乱曰(决绝)）；产出 史料/离骚-别字版-结构版.md、史料/离骚-结构版.md（标注版）、input/lyrics/chuci/离骚_别字版_结构版.txt + A/B 分段（A=1-98求索止，B=99-190神游起）
- 2026-10-17（楚辞系列·离骚全文 14.7min 完成）：**8+8 验证成功**——段A(1-93句·悲愤) 6:44 + 段B(94-177句·神游→乱曰) 8:00，同调双风格卡，ffmpeg 0.6s crossfade 拼接 → **离骚_全文_v1_拼接.mp3 14:44(884s)**；单段 max_duration 720s 已够，无需改代码；**16 分钟=两段生成+拼接方案已跑通**（后续可做 v2 优化：提速 2.2→2.6 字/秒或增加复沓拉满 16+）；别字版 0 生僻字残留
- 2026-10-17（楚辞系列·离骚原文唱·8+8两段生成中）：**用户纠偏：只唱原文不新写词**——离骚全文(王逸章句·维基文库底本)繁转简定稿 2485字/177句，**别字版 v4 落盘 input/lyrics/chuci/离骚_别字版.txt（0 生僻字残留，同音同调换字）**+ 标注版(正字)离骚_标注版.txt；**8 分钟不够（全文≈17.6 分钟）→ 8+8 两段方案**：段A(1-93句·悲愤 art rock→metal)9.1min + 段B(94-177句·神游→乱曰)8.4min，切点在“路漫漫其修远兮”神游起，同调同风格卡(上/下 style 已写)，两段 generate.py 生成后 join_audio 拼接；seed 834501/834502 生成中
- 2026-10-17（楚辞系列·心境三态+欢快象限示范）：**用户确立心境-曲风映射**（art rock=悲伤/金属工业=愤恨/reggae EDM=欢快，篇目速查入 风格配器库 §11）；渔父 v2 谈话式 ✅ 4:16（东问西答：电琵琶竹笛=屈原、电吉他贝斯=渔父）；山鬼 v1 谈话式 4:20（截断尾部，已补 _outro 渐弱版）；《橘颂》欢快 reggae 生成中（seed 834311，反拍+手鼓+笛子欢句）；渔父 v1a/v1a2 为你侧已产
- 2026-10-16（楚辞系列·全卷文案+谈话式配器创作启动）：**03-08 六节文案确认齐全**（五节 ignis 提示词已补全/确认，含重复目录 3-天问 等套醒）；**用户定调楚辞摇滚配器=电琵琶×古筝×竹笛 ×电吉他贝斯 谈话式**（已入 风格配器库 §10：东问西答/对句间奏/合流副歌）；**渔父 v2（谈话式）+ 山鬼 v1（谈话式）生成中**（词稿复用 input/lyrics/chuci/ 渔父_别字版/山鬼_别字版，seed 834301/834302，产出 output/chuci/）；渔父 v1a/v1a2 为你侧已产（3:48/3:38 folk 对唱），山鬼词稿亦为侧产
- 2026-10-16（楚辞系列·封面 ignis 版）：**楚辞 4 张封面 ignis gpt-image 中文版完成**（九歌专辑/国殇/离骚专辑/离骚单曲，2048² 主图+800² 备用，含中文标题，_v2_ignis 命名入册；Agnes 底版保留留档）
- 2026-10-16（楚辞系列·离骚文案+封面）：**《楚辞之歌-离骚》六节体例文案完成**（根目录+文案/同步，长歌/乱曰 2 档曲目表，ignis 提示词入五节）；封面 Agnes 底版 2 张（专辑+单曲 1024²）；曲目待产（规划卷）
- 2026-10-16（楚辞系列·九歌文案+封面）：**《楚辞之歌-九歌》六节体例文案完成**（根目录+文案/同步，国殇单曲文案另置）；封面 Agnes 兜底出底版 2 张（专辑 1024² + 国殇 1024²，纯意象无字），ignis 中文版提示词已写入文案五节待用户侧运行；国殇 v2 别字版 3:07 四件套齐
- 2026-10-16（楚辞系列·歌词双版+国殇第2轮）：**用户确立歌词双版交付**（标注版=人看唱：正字+注音+释义；别字版=模型读：同音同调高频字；音频只认别字版；系列总册§10）；**试听定论：主攻别字版逐轮逼近**（易字版降为兜底）；国殇 v2 别字版已换更常见同音字（毂→鼓/殪→意/枹→福/躐→烈/披→批）生成中 seed 834203
- 2026-10-16（楚辞系列·国殇第1轮）：**别字版 vs 易字版对照已生成**——《国殇》v1a别字版 3:13 / v1b易字版 3:28（同风格 seed 834201/834202，四件套 + Demucs 分离 + Whisper 转写）；Whisper-small 对歌声幻觉严重、仅作低配探针；试验记录 docs/楚辞/试验-国殇-别字vs易字-第1轮.md；**待用户人耳试听定版**；产物 output/chuci/ + output/chuci/stems_*
- 2026-10-16（楚辞系列·易字/别字守则）：**用户确立“同音别字法”解决 YuE2 咬字**——生僻字→同音同调常用别字（毂gǔ→古、殪yì→义、枹fú→扶、怼duì→对、躐liè→列…），只动音不动句；**双版本隔离**：别字版只喂模型出音频，歌词卡/字幕/曲谱用原文正字；**逼近闭环**：生成→试听→圈咬错字→换更贴同音字→再生成逐轮收敛。易字版（近义替换）降为兜底。已入 系列总册·创作纪律§9 与 篇目档案·附易字守则；《国殇》原文→别字版→易字版三栏对照+别字完整唱词已落盘，待生成试验
- 2026-10-16（楚辞系列·易字守则）：**用户提议“生僻字换常用字”解决 YuE2 咬字**——确立“字级白话、不动句骨”三档规则（保留/替换/拆解），入 系列总册·创作纪律§9 与 篇目档案·附易字守则；《国殇》原文→易字对照表已落盘，待生成试验（原字版 vs 易字版咬字对比）
- 2026-10-16（楚辞系列开卷）：**为《楚辞》原典谱曲的专辑组启动**——`albums/楚辞之歌/`（8 张专辑目录：01-离骚/02-九歌(11篇)/03-天问/04-九章/05-楚士/06-招魂/07-宋玉-九辩/08-楚声余响，各含 专辑信息.md+歌词/封面/歌曲 子目录）+ 系列总册 README（分卷地图/创作纪律/命名规则）+ `docs/楚辞/楚辞篇目档案.md`（17 卷原文档案+hook 句+谱曲建议）；词稿目录 `input/lyrics/chuci/`，出品目录 `output/chuci/`；风格衔接 风格配器库 §9 楚辞启示录；试水建议：国殇→渔父→山鬼
- 2026-10-16：**历史摇滚专辑封面与 9 张歌曲封面全部改用 ignis gpt-image 重新生成**（专辑封面含中文标题"义名之歌·X"；歌曲封面含歌名+人名，妇好/商汤/伊尹/比干/大禹/文王/武王/周公旦/姜子牙；1024+800，Agnes 旧版全改名 _v1_agnes 留档）；**三张专辑文案完成，主档 = albums/<专辑名>/专辑文案.md**（docs/ 备份已由用户清理）；albums/README + SESSION 索引同步
- 2026-10-14（夜班）：**三首新曲双版本完成**（义名之歌-商-卷1：网开一面 4:22/4:25 · 鼎中乾坤 4:32/4:35 · 七窍心 4:34/4:52，均完整收尾+四件套+封面）；新增《人物评价表》（孙子兵法十维×23人）与 scripts/pad_lyrics.py；夜班日志 docs/夜班-2026-10-14.md
- 2026-10-14：**历史摇滚系列启动（夏商周卷；当日由"武侠摇滚"更名）**。人物库大纲 `docs/history-rock/人物库.md`（11 人 + 传说层，含主要史料列与状态列）；首篇故事《披甲而战》_商_约前1200_妇好.md（约5600字，文内〔注n〕标注史料来源，17 条出处）。故事命名规则：歌名_朝代_年代_人名.md
- 2026-09-21：《一夫当关》延长任务：YuE2 无音频续写能力 → 开发通用工具 scripts/extend_audio.py（分析→同风格续段→拼接→交付）✅ 实测 167s→480s 拼合版 output/yue2/一夫当关_续写版8min.mp3
- 2026-09-21：**《歌曲生成规则》v1 生效**（docs/歌曲生成规则.md）：①默认中文发声 ②四件套交付(音频/歌词/ABC/HTML)。generate.py 已按规则改写(自动追加 Mandarin Chinese vocals + save_song_package)；lib_comfy 新增 extract_score_abc/render_sheet_html/save_song_package（从 ComfyUI history 节点2 text 提取 ABC）
- 2026-09-21：新工具落库 analyze_audio.py / extend_audio.py / transpose_abc.py；lib_comfy 新增 analyze_audio/join_audio/to_delivery/engine_audio_path；config.json 新增 comfyui_output_dir；需求文档 docs/功能需求_音频续写与Cover.md（P0✅ P1 待 SheetSage2）

- 2026-09-16：需求文档 v1.0 完成；convert_audio 工具完成并已实际使用；歌词核查完成（见 docs/歌词核查报告.md）；v11/v13 歌曲文件被用户改名为中文名
- 2026-09-16（续）：TECH_NOTES v2 增补“从零部署”前置清单；新增 config.json（comfyui_url 可改），scripts 全部改为读配置；AGENTS/SESSION 同步更新
- 2026-09-16（终）：Music3 本地节点验证通过（180s 测试版 music3_test_00001.flac）；新增 scripts/music3_generate.py + config music3 节；散落临时文件全部归拢到 tmp/；新增 .gitignore 忽略 tmp/
- 2026-09-16（Music3 用户反馈）：①未唱完 ②旋律不如 YuE2 ③中文发音清晰。采用用户抽卡法：probe=4×60s 多 seed 试旋律记住 seed → final=同 seed 300s 完整版（已固化为 music3_generate.py --mode probe/final；4×60s 抽卡进行中）
- 2026-09-16（Music3 根因实验）：**同 seed 只有同时长才可复现（重渲染 60s 相关 1.000）**；时长改变旋律全变（60s vs 300s 前60s 相关 0.028、60s vs 150s 相关 0.019）。原因疑似 CUDA graph 注册 generator RNG 状态（comfy/model_prefetch.py graph.register_generator_state）→ RNG 消耗节奏与总帧数耦合。**规则：抽卡时长必须=定稿时长**；若重启 ComfyUI 加 --disable-cuda-graphs 后验证 60s→300s 旋律延续是否恢复（待测）

## 当前状态

- ✅ 六类需求文档：`README.md`、`TECH_NOTES.md`（已入 git）
- ✅ 工具链：scripts/{lib_comfy,generate,extend,cover,separate,transcribe}.py、tools/convert_audio.{ps1,bat}
- ✅ YuE2 8 分钟能力验证：v12 纯器乐 8:29（spectral 完整）、v13 歌曲 7:31
- ✅ 歌词核查：v11(4:13) 实际唱的是中文歌词（发音变形）；v13(7:31) 人声为嘶吼/无词，无法还原文字；两首无真实英文歌词（用户已接受）
- ⏳ 待办/可选：
  - **Music3 试听**：scripts/minimax_music3.py + caption/歌词已备好（input/captions/melodeath_pipa_m3_caption.txt、input/lyrics/一百五十年的伤痕.txt），**本地 ComfyUI 节点已跑通（scripts/music3_generate.py probe/final 模式，无需 api_key）**；3×300s 已交付，用户自行手动抽卡中；YuE2 官方工具链 H:\AI\YuE run_yue2 已跑通（flash 补丁待 fork 流程确认 / 或切 eager）
  - 英文歌词版《一百五十年的伤痕》（歌词驱动模式，v8 先例咬字最准）
  - SFX 快速验证（8s 枪声试验；结论大概率：走独立 T2A 或素材库）
  - P1：描述→歌词 LLM 接入；谱面变换工具（转调/重配器）

## 楚辞之歌系列（规划中 · 2026-10-16 开卷）

| 内容 | 说明 | 位置 |
|---|---|---|
| 系列总册 | 分卷地图/创作纪律/命名规则/状态总览 | albums/楚辞之歌/README.md |
| 篇目档案 | 17 卷原文档案+hook+谱曲建议 | docs/楚辞/楚辞篇目档案.md |
| 子专辑×8 | 各含 专辑信息.md + 歌词/封面/歌曲 | albums/楚辞之歌/01-离骚 … 08-楚声余响 |

**已产歌曲（output/chuci/ · 全部四件套）**
| 曲目 | 版本 | 时长 | 说明 |
|---|---|---|---|
| 离骚乱曰 | v1 / v1a2 | 5:37 / 4:50 | 你侧已产（乱曰浓缩章） |
| 国殇 | v1a别字 3:13 / v1b易字 3:28 / v2别字 3:07 | - | 我的咬字对照三版 |
| 渔父 | v1a 3:49 / v1a2 3:38（你侧）· v2谈话式 4:16（我） | - | v2=电琵琶竹笛×电吉他贝斯东问西答 §10 |
| 山鬼 | 九歌 v1 4:03 / v1a2 5:40（你侧）· v1谈话式 4:20（我，_outro 版已补） | - | 空灵女声×谈话式 |
| 橘颂 | v2 reggae 3:27（我，v1 2:01 过短留档） | - | 欢快象限示范（§11 reggae） |

## 成品索引（可听）

| 文件（basename） | 时长 | 说明 | 位置 |
|---|---|---|---|
| melodeath_pipa_instrumental_8min_v2_00001 | 8:29 | 旋律死金+电琵琶 纯器乐（Vocal 清零+Demucs 双保险） | ComfyUI/output/audio/YuE2/ + YuE2_no_vocals/ |
| 一百五十年的伤痕（=v13 歌曲） | 7:31 | 旋律死金+电琵琶+中文人声 | ComfyUI/output/audio/YuE2/ 与 d:\Users\Admin\Music\260916\一百五十年的伤痕.mp3 |
| 一百五十年的伤痕 1（=v11 歌曲） | 4:13 | 初版歌曲（中文词演唱，发音变形） | 同上 |
| 废墟里的证人 / 证人2 | 7:36 / ~7:40 | 用户自行生成；已 m4a→mp3（320k） | d:\Users\Admin\Music\260916\ |
| 钢铁洪流_v1_工业金属 | 3:22 | 中文工业金属摇滚（YuE2 官方工具链 cot=full） | output\yue2\（音频+score.abc） |
| 钢铁洪流_v2_电琵琶和声 | 3:23 | 同 Vocal 旋律/歌词，sus2/sus4 五声色彩和声+v2.abc | output\yue2\（音频+score.abc） |
| m3_final_0001\/2\/3（Music3） | 5:00 | Music3 本地 300s×3（seed 831105\/831106\/831107） | ComfyUI/output/audio/YuE2/ |
| m3_probe_seed8311xx（Music3） | 1:00×4 | Music3 60s 抽卡版 | ComfyUI/output/audio/YuE2/ |
| 一夫当关_延长版_8min | 4:47 | 同风格重制(首版, YuE2 上限内自然收尾) | output/yue2/ |
| 一夫当关_续写版8min | 8:00 | 续写拼合版: 原曲167s+同风格续段313s (extend_audio.py) | output/yue2/ |
| 三号宿舍_8min_女声 | 7:34 | 女声 8 分钟锁谱版(244小节, seed 831403) | output/yue2/ |
| 沼泽蒲公英 | 6:10 | Heavy/Dark Cyberpunk/80s Game OST 重金属中文叙事(电琵琶主奏) | output/yue2/ |
| 专辑文案《刀锋入梦》 | - | 喜马拉雅武侠摇滚催眠专辑文案 + 封面 | docs/喜马拉雅专辑文案_刀锋入梦.md + output/yue2/刀锋入梦_封面.png |
| 专辑文案《星海漫游指南》 | - | 喜马拉雅神秘/宇宙/时空/生命主题专辑文案 + 封面 | docs/喜马拉雅专辑文案_星海漫游指南.md + output/yue2/星海漫游指南_封面.png |
| 专辑文案《刀锋入梦 II：霓虹江湖》 | - | 喜马拉雅系列第二部：摇滚+电音+江湖(与第一部催眠形成对照) + 封面 | docs/喜马拉雅专辑文案_刀锋入梦2.md + output/yue2/刀锋入梦2_封面.png |
| 三号宿舍_8min | 5:27 | 男声完整版(自然收尾, seed 831402) | output/yue2/ |
| 三号宿舍_4min | 4:00 | 初版(240s 截断, 已被用户删除) | output/yue2/ |
| 三号宿舍_4min | 4:00 | 初版(240s 截断, Duration limit reached) | output/yue2/ |

| 专辑封面×3（商/夏/西周 卷1） | - | ignis gpt-image 重出（含中文标题 1024+800）：商/西周=v2，夏=v3；Agnes 旧版改 v1_agnes 留档 | albums/{商,夏,西周}-卷1/封面/义名之歌-*-卷1_专辑封面_v2/v3_gptimage(_800).png |
| 专辑文案×3（商/夏/西周 卷1） | - | 名字/意境+标签+卖点+简介+发布清单；主档随专辑 | albums/{商,夏,西周}-卷1/专辑文案.md |
| 歌曲封面×9（gpt-image） | - | 妇好/商汤/伊尹/比干/大禹/文王/武王/周公旦/姜子牙；含歌名+人名 1024+800；Agnes 旧版 _v1_agnes 留档 | albums/{商,夏,西周}-卷1/封面/《歌名》_朝代_年代_人名(_800).png |
| 披甲而战_v1_yue2（YuE2） | 2:46 | 历史摇滚·战鼓摇滚 中文（妇好），seed 831501，四件套，320k | output/history-rock/ + albums/义名之歌-商-卷1/歌曲/ |

| 披甲而战_v1L4_yue2（YuE2·定稿） | 5:10 | 词v4(574字)·战鼓摇滚·完整收尾·seed 831501·四件套 | output/history-rock/ + albums/义名之歌-商-卷1/歌曲/ |
| 披甲而战_v2b_music3（Music3·定稿） | 4:55 | 词v4·seed 831109·caption+标签词 | output/history-rock/ + albums/义名之歌-商-卷1/歌曲/ |
| 披甲而战_vB_yue2_artrock（YuE2·风格试验） | 4:40 | Art Rock·竹笛/琵琶/男高音吟诵·seed 831601·四件套 | output/history-rock/ + albums/义名之歌-商-卷1/歌曲/ |

| 三过家门_v1b_yue2（YuE2·定稿） | 5:55 | 史诗民谣摇滚·男声苍茫·词583字·seed 831701·四件套+封面 | output/history-rock/ + albums/义名之歌-夏-卷1/ |
| 三过家门_v1a_yue2（340s 截断） | 5:40 | 留档不交付（结尾截断） | output/history-rock/ |

| 网开一面_v1_yue2（YuE2 变体A） | 4:22 | 开国颂歌·词573字·seed 831801·四件套+封面 | output/history-rock/ + albums/义名之歌-商-卷1/ |
| 网开一面_v1b_yue2（YuE2 变体B） | 4:25 | 开国颂歌·seed 831802·四件套 | output/history-rock/ + albums/义名之歌-商-卷1/歌曲/ |

| 七窍心_v1_yue2（YuE2 变体A） | 4:34 | 悲情硬摇滚·词604字·seed 832001·四件套+封面 | output/history-rock/ + albums/义名之歌-商-卷1/ |
| 七窍心_v1b_yue2（YuE2 变体B） | 4:52 | 悲情硬摇滚·seed 832002·四件套 | output/history-rock/ + albums/义名之歌-商-卷1/歌曲/ |

| 鼎中乾坤_v1_yue2（YuE2 变体A） | 4:32 | 智谋techno·词589字·seed 831901·四件套+封面 | output/history-rock/ + albums/义名之歌-商-卷1/ |
| 鼎中乾坤_v1b_yue2（YuE2 变体B） | 4:35 | 智谋techno·seed 831902·四件套 | output/history-rock/ + albums/义名之歌-商-卷1/歌曲/ |

| 愿者上钩_v1a_yue2（YuE2 变体A） | 4:08 | 智谋 techno-art·古筝琶音·词591字·seed 832101·四件套+封面 | output/history-rock/ + albums/义名之歌-西周-卷1/ |
| 愿者上钩_v1b_yue2（YuE2 变体B） | 4:14 | 智谋 techno-art·seed 832102·四件套 | output/history-rock/ + albums/义名之歌-西周-卷1/歌曲/ |

| 羑里_v1a_yue2（YuE2 A卡·古琴慢板） | 4:32 | 哲王·忍·悲凉·词605字·seed 832201·四件套+封面 | output/history-rock/ + albums/义名之歌-西周-卷1/ |
| 羑里_v1b_yue2（YuE2 B卡·ambient管弦） | 4:22 | seed 832202·四件套 | output/history-rock/ + albums/义名之歌-西周-卷1/歌曲/ |

| 牧野_v1a_yue2（YuE2 A卡·史诗金属×唢呐） | 4:41 | 战神·燃·狂·词620字·seed 832301·四件套+封面 | output/history-rock/ + albums/义名之歌-西周-卷1/ |
| 牧野_v1b_yue2（YuE2 B卡·world-rock×电琵琶） | 4:30 | seed 832302·四件套 | output/history-rock/ + albums/义名之歌-西周-卷1/歌曲/ |

| 吐哺_短档（周公·4曲制样板） | 3:37/4:11/5:52/5:53 | 短2（殿乐4:11/说书留档）+叙2（史诗5:52/说书5:53）·词631/760/1081/991·四件套+封面 | output/history-rock/ + albums/义名之歌-西周-卷1/ |

| 商卷1短档6人（盘庚/武丁/傅说/微子/祖己/仲虺） | 12版 | 迁殷3:16/4:10 · 复兴4:39/4:11 · 版筑3:40/4:00 · 去国4:25/3:56 · 雊雉4:29/3:15 · 诰3:43/4:19——四件套+封面 | output/history-rock/ + albums/义名之歌-商-卷1/ |

| 贪天之功_v1_yue2（YuE2·笛子+琵琶·中速） | 4:57 | 介子推·不言禄·词575字·seed 835101·四件套 | output/history-rock/ |

更早的作品（melodic_heavy_metal 系列、pure_instrumental_metal 等）曾存在 ComfyUI/output/audio/YuE2/，部分被用户整理/移走，以磁盘现状为准。

## 交付规则（2026-09-17 起）

- **YuE2/Music3 成品交付一律 mp3（320kbps，libmp3lame）**；flac 仅存原生工件于引擎 outputs（H:\AI\YuE\skills\yue2-music\outputs\），交付目录不落 flac
- 转换工具：tools/convert_audio.ps1（-SourceExt flac -TargetExt mp3 -Bitrate 320）

## 用户偏好（重要）

- 中文交流；沟通结果附 文件路径 + 时长 + 试听要点
- “8 分钟”接受 7:50-8:20 近似
- 歌词重排/模型自行改词可接受（“完稿”即收）
- 纯器乐 = 不允许人声；中文歌词要准（歌词驱动模式下咬字最好）
- 音效需求：YuE2 不做，建议其他方案
- 工具化诉求强：新需求尽量沉淀为可复用脚本（ps1/bat/py）
- **Agent 创作纪律（2026-10-14）：不删、不破坏**——作品只增不改，新版本追加命名，废弃版标注保留不删除

## 常用服务状态

- ComfyUI：127.0.0.1:8188（单 GPU，任务排队；托管方式：后台 pwsh 任务）
- 沙箱：当前会话 danger-full-access；pip 不可用（wheel 手动解包）
- Whisper：whisper_models/whisper-small（transformers 格式，需 pipeline 设置 tokenizer.pad_token_id=eos_token_id 才能批处理）

## 会话补充记录（2026-09-18）
- 参考仓库 japanese-composition-skills（Claude Code 风格日式作曲技能库，11 skill：和弦进行/转调/编曲/混音等）已克隆到 H:\AI\ComfyUI_windows_portable\skills\japanese-composition-skills（当前目录非 git 仓库，普通 clone 非 submodule）
- 曲谱渲染：自动注入 %%barNumbers 1 显示小节编号；播放高亮=事件自带 SVG 元素着色（elements 双层嵌套，实测通过）

### 《钢铁洪流》v3（旋律金属 + 萨克斯，2026-09-18）
- 需求：参考 jp skills（japanese-composition-skills）生成旋律金属版并加入萨克斯管
- 做法：iron_v3.abc == v1 派生（Vocal 零改动，33 条 Ins 行改写为次中音萨克斯旋律线：主题-变奏-句尾fill-间奏solo-尾呼）；request industrial_v3.json（style 旋律金属+萨克斯，148 BPM，seed 831203）
- 生成：run_yue2 generate --abc-file + cot full + 本地模型路径（ComfyUI models\yue2\YuE2-3B / YuE2-Vae，offline）→ 229.5s 音频，185.5s 生成
- 校验：compare --voices Vocal 33 行零差异；歌词顺序=request 相同原文
- 交付：output\yue2\ 钢铁洪流_v3_旋律金属萨克斯.mp3(320k) + .score.abc + _曲谱.html（曲谱播放注 %%MIDI program 66 次中音萨克斯 per Ins 段、program 0 per Vocal 段；render_sheet.mjs 新增 sax 参数）
- 注意：--offline 必须显式传本地模型路径；外部 abc 用 generate（all-modes 不收 abc）

### 曲谱鼓/多乐器答疑（2026-09-18）
- 用户问：曲谱似乎只有主乐器，有没有鼓？各乐器如何演奏
- 原理：YuE2 官方 abc_tools 硬校验只接受 V: Vocal / V: Ins 两声部（简谱语义骨架）；鼓/贝斯/节奏吉他/键盘由模型按 style 在音频生成时自动编配，不进谱面
- 曲谱播放（abcjs）只发出谱面声部（Vocal 钢琴 + Ins 萨克斯）→ 与成品音频差异即演示谱 vs 满编音频
- 新增演示能力：渲染端可注入第三声部 V: Drums（clef=bass, %%MIDI program 118 synth drum）；16 分 rock 8-beat pattern（kick=D,(36) snare=a(38) hh=d'(42)），每段与 Vocal/Ins 小节对齐，末小节 fill
- 产物：output\yue2\iron_v3_drum_demo.abc + 钢铁洪流_v3_带鼓演示_曲谱.html（33 处 prog66 萨克斯 + Drums 三声部）
- 演示谱仅供曲谱播放演示；YuE 生成仍用两声部母版（iron_v3.abc）

### 鼓谱改真鼓点（2026-09-18）
- 用户：鼓谱直接用鼓点播放比较好，现在有好几种音色（初版用 program 118 synth drum + 三音高，听感是音调非鼓）
- 正解：abcjs 原生支持 %%MIDI drummap <abc音> <GM鼓键> + V: Drums clef=perc（自动走 GM Channel 10 打击乐，音高映射真实鼓）
- 本曲映射：D,->36 底鼓 / a->38 军鼓 / d'->42 闭镲；render_sheet sax 参数保留（Ins 萨克斯 program 66）
- 已验证：Edge headless 渲染 4.9MB DOM、Drums 声部正常、无 JS 错误；产物 output\yue2\钢铁洪流_v3_带鼓演示_曲谱.html + iron_v3_drum_demo.abc

### 鼓点只响第一段修复（2026-09-18）
- 现象：带鼓演示曲谱只有第一段有鼓点，后续段无
- 排查：谱面数据全曲 66 段鼓行齐全（html 372 处鼓音符）；缺的是播放层通道——abcjs 源码 2612 行：只有 %%MIDI program 128 才切换 MIDI Channel 10 打击乐通道
- 修复：Drums 声部前注入 %%MIDI program 128（+ clef=perc + drummap D,36/a,38/d',42，全全局）→ 重渲染
- 音色：gleitz FluidR3_GM percussion-mp3 每音高一 mp3 文件（curl：C2/D2.mp3 200；F#2(hi-hat) 404 待确认）
- headless 诊断坑：带外部 src 脚本的页面在 --dump-dom 下内嵌脚本不执行（src 请求疑似挂起），纯内嵌 PING 正常；已验证改用 curl/直接验证渲染产物
- 产物：output\yue2\钢铁洪流_v3_带鼓演示_曲谱.html（prog128+drummap+66 萨克斯）

### 演奏不同步修复（2026-09-18）
- 现象：曲谱播放时鼓跨越多个段/很远的段一起亮；用户期望一个段（多小节）内乐器同步进行
- 实证（headless）：事件时序正常（line 单调推进）；事件元素坐标均在同一系统内相邻 staff（176/237/344）——高亮本身不跨系统
- 真因：鼓段插入数为 66（每个 Vocal/Ins 段后都插）= 旋律段(33) 的 2 倍；abcjs 把 V/I/D 按并行声部同时推进 → 前 33 系统后 Vocal/Ins 结束，后 33 系统只剩鼓独奏（lines=66, staffDist 后段=1）
- 修复：make_drum_demo.py 只插 Ins 段后 → 33 鼓段与旋律同长；结构验证 staffDist={3:33} 全三声部同系统，noteTimings 993、时长 205s 与旋律一致
- 高亮升级：template.html CURSOR 小节约束（hlMeasure/hlLine 变化才 clear，同小节三声部整块保持亮、换小节切换）→ 三版重渲染
- abljs 并行语义：多 V: 声部同时开始推进（非顺序）；鼓须与旋律段等长才同步

---

## 历史摇滚系列 · 夏商周卷（2026-10-14 启动；当日更名：武侠摇滚→历史摇滚，目录 wuxia→history-rock）

- 人物库大纲：`docs/history-rock/人物库.md`（专辑地图：义名之歌-夏/商-卷1/西周-卷1、恶名之歌-商-卷1/西周-卷2 + 春秋战国卷预告）
- 故事：#1《披甲而战》_商_约前1200_妇好.md（**第一人称版 v1.1 已出稿**：正文一至六“我”自述、楔子/尾声/身后诸事全知；史料〔注〕17 条原样保留）
- 流程：史料→故事（agent 手写，文内〔注〕标注来源）→审稿→歌词（agent 手写）→配图（Agnes 免费图片模型，包见 H:\AI\AgnesGenWorkFlow）→多引擎生成（YuE2 主 / suno 对比 / Music3·step 备用；四件套交付）→组专辑 albums/→发布（喜马拉雅/汽水）
- 封面命名与故事文件一致（歌名_朝代_年代_人名.png）；写作原则：简单易懂、以史料为基，戏剧色彩自定
- 输出目录：**本课题图片+音频统一 `output/history-rock/`**（与历史 output/yue2 等分离）；agnes-output/ 留生成原图
- 引擎经验（用户实测 2026-10-14）：**YuE2 好听率远高于 Music3、接近 suno6** → 生成优先级 YuE2(主) > suno(外网) > Music3/step(备用)
- **恶名之歌卷**：已立项（反面人物专卷；骂法三铁律：以史料为基 / 史诗控诉·史官审判 / 争议人物另开枭雄卷；"红颜祸水"类并入暴君曲不开骂）
- 专辑：一张专辑 = 朝代 × 义/恶 名，命名 `义名之歌-<朝代>-卷N` / `恶名之歌-<朝代>-卷N`（卷号朝代内起算，一时期可多张，次代重启）；**10 首/张** 标准（EP 3-5 亦可）；专辑地图+人物分卷见 docs/history-rock/人物库.md
- 妇好线：故事 ✅（第一人称 v1.1）；封面 ✅；词 v4（574字；教训：中文唱速实测≈2.2字/秒，≤530字必<4min）；曲风矩阵已入库；**定稿双版：v1L4 YuE2 5:10 + v2b Music3 4:55——待试听定案**
- 大禹线：《三过家门》故事✅ 词✅(583字) 封面✅ 歌✅ v1b（史诗民谣摇滚）——**待用户试听**
- **试听反馈（白班 2026-10-15）**：妇好《披甲而战》=为国而战感 ✅；比干《七窍心》歌词催泪 ✅；伊尹《鼎中乾坤》歌词引发治国之道思考 ✅；**歌词与歌曲已正确匹配**（此前的 2:40 断词问题已解决）；用户自行修复过部分 mp3/歌词文件（尊重用户改动，不覆盖）；YuE2 部分字发音错误=模型层限制，无工具解法（对策：歌词驱动+清嗓+避闭口音堆叠）
- **问题与补救（2026-10-15）**：大禹《三过家门》两版结尾戛然而止（歌唱完但曲子被切断）→ 已产 _outro 版（ffmpeg 残响尾音+8s 三角渐弱：v1b 355.4s / v1a 340.6s，原版保留）；上游防：style 加"resolve & fade"提示 + 词稿留 [Outro]，已写入风格配器库 §8
- **坑（2026-10-15）**：背景脚本 workdir=scripts 时必须用绝对路径传 --lyrics/--out，相对路径会 FileNotFoundError（《吐哺》叙A2/叙B2 三连败后已修正重发）
- **观察（2026-10-15）**：抓耳短版在颂歌慢板风格下，631→760 字都落在 3:37-3:40（pad 追加在 Final 后=模型不唱）；工具已改为 Final 前插入；史诗颂歌类再快：盘庚 v1a 608字→3:16。短版分布 3:16-4:41（随风格唱速浮动）——抓耳版下限政策待用户试听后定
- **事故（2026-10-15）**：仲虺 v1a 被重复提交两次（重试时参数带错把 v1a 当 v1b 发），v1b 漏生成；已补发真 v1b（seed 833002 techno 卡）。教训：批量补发时必须逐一核对 seed/prefix/out 与目标版本一致
- **ps（2026-10-15）**：style 文本禁用英文撇号（PowerShell 单引号会截断命令——微子 v1a 因此挂过一次）
- **屈原《求索》完成（2026-10-15）**：战国卷首·楚辞风样板（楚辞启示录 §9）——短 v1a 4:28/v1b 4:13、叙 n1a 5:18/n1b 6:32；四件套+封面入 albums/义名之歌-战国-卷1/；下一棒：后羿《射日》（神话层神游体放飞）
- **别字版·检索状态（2026-10-15 复审）**：simple MCP 重启后客户端会话仍报 "Session not found"（需宿主重连/新会话）；web_search 仍缺 DEEPSEEK_API_KEY——网络论证继续待补；已按原理产出《求索》别字版原型（替换表见 _meta/别字版文件）
- **荆轲《击筑》完成（2026-10-15）**：战国卷#2、刺客暗黑摇滚、单抽 v1（4:44，别字版 筑→逐）；故事9注、封面 ignis（含中文）；入 albums/义名之歌-战国-卷1/
- **双版词规 v3（2026-10-15 用户定版）**：别字版=标准版全量映射高频同音字，固定喂 YuE2；标准版永不改。用户试听结论：《求索》A/B 均好听，但别字/标准版难辨咬字差 → 统一以高频别字版喂模型。
- **ignis 接入（2026-10-15）**：依 H:\Works\FeiTuPrj_H3\Docs\IMGFLOW_04_Ignis.md —— CLI 在 FeiTuPrj_H3\.tools\ignis\，调用前 `$env:USERPROFILE='H:\Works\FeiTuPrj_H3\.tools\fake-home'`，`ignis imagine --model gpt-image`；本会话可经 pwsh 直调（积分计费，用户已授权封面用途）
- **离骚·乱曰（楚辞之歌·01-离骚）完成（2026-10-17 夜班）**：v1a2 4:50（词619）+ v1 5:37（词532留档）；别字版（裔→义、阍→昏等）；ignis 封面待产
- **山鬼（楚辞之歌·02-九歌）完成（2026-10-17 夜班）**：v1a2 5:40（词603，空灵女声）+ v1 4:03（词539留档）；别字版（薜荔→必厉 等）；ignis 封面二度限流待补
- **渔父（楚辞之歌·05-楚士）完成（2026-10-17 夜班）**：v1a2 3:38（词616，对唱folk）+ v1a 3:49（词538留档）；别字版首应用（濯→卓等）；ignis 封面触发 Cloudflare 限流待补
- **后羿《射日》完成（2026-10-15）**：夏卷1传说层、楚辞神游体×力量金属、单抽 v1（4:42，别字版仅 脩→修）；四件套+封面入 albums/义名之歌-夏-卷1/
- **人物事迹.md=专辑第一文件（2026-10-17 确立）**：义名/恶名建卷先写 文案/人物事迹.md（梯队/身份/功绩/美德或罪状/史料来源），agent 负责检索确认；已入 专辑制作规范 §0.5；商卷1 用户已放首份范本（含箕子/商容 → 建议名册 10→12 + 恶名卷同建，待用户点头）
- **恶名-商-卷1 首曲《剖心》完成（2026-10-19 夜）**：帝辛（纣）·工业死嗓试点 v1 5:40（词775，正史主诉牧誓/殷本纪，别字版 醢→海/脯→腐）；入册 albums/恶名之歌-商-卷1/；ignis 封面待产
- **引擎仓库分流整理（2026-10-19）**：①节点库 ComfyUI-FL-YuE2：main=aa66e12（上游最新，含 8189fde YuE2 全载提速）；**生产分支 rev/max_duration_720 = aa66e12 + 1d79ce0（720s 补丁）**（当前 checkout，nodes.py 已核验）——已提交待用户推送（注意 origin 仍指 filliptm，推送到自己的 fork 需另加 remote）②官方 YuE fork（H:\AI\YuE，redcool/YuE）：pin c8c78bd，已含 tag yue2-music-v1.2.0；落后上游 24 提交为文档级，暂不追。③结论：分流本已存在（redcool/YuE + fix/flash-probe），本轮完成规范化而非新建
- **洪范 v1b3 公平版（2026-10-19）**：4:10，副歌=洪范核心「皇建其有极/王道荡荡/无偏无党/天下为公」×4（用户定核心=公平）；v1b(5:40 截断)/v1b2(278短) 留档；教训：B 卡颂歌 716 字撞 340s cap 截断→词量压至 ~530 防截断
- **武庚《叛乱》双抽完成（2026-10-19）**：v1a5 4:20（工业暗黑）/ v1b5 4:25（史诗叙事）；首曲全程执行「史料检索优先」（史料检索.md 入 stories）与「别字版带官方标签」（[Intro/Verse/Chorus/Bridge/Outro]）；迭代 v1a/b(724)、v1a3/b3(401)、v1a4/b4(492) 留档。**词量教训：短歌词量须人工写足 ~600，勿靠自动补副歌轮次循环（加密过头/不足都出过）**
- **队列推进（2026-10-19）**：恶名《酒池》双抽 v1a2 3:51（工业techno）/v1b2 4:25（工业金属）；西周《甘棠》双抽 v1a/v1b（民谣×电子 / chill-techno×古筝，词 531，蔽芾→蔽肺）；两者均史料检索先行、别字版官方标签
- **恶名-西周-卷1 词稿全绿（2026-10-19）**：三监 ✅ + 弭谤（606·厉王）+ 烽火（653·幽王·褒姒背锅并入·传说层注）——三曲 audit 全 PASS；专辑信息/每曲文案同步；待渲染入队
- **恶名-汉-卷1 首曲《人彘》（吕雉）双引擎 AB（2026-12-21）**：词稿《人彘》_汉_约前194_吕雉（正常版 645 字 PASS；别字版 `彘→志`/`笏→户`/`舂→冲` 已入 make_bz EASY）；YuE2 A/B 4:43/4:54（seeds 1420001/1420002）、ACE A/B 4:52/4:52（seeds 1420101/1420102，Studio 6.0 acemusic-flash-bf16）；入册 albums/恶名之歌-汉-卷1/歌曲/（4 个 mp3，192k）+ 歌词四件套，专辑信息已更新。发现 ACE 默认 duration 240 会截成 4:00：render_song.py 已改为按歌词长度自动估算（去标签去空白字数/2+30s）；人彘/凿空旧 240s 版移到 archive/ace_240s_20261221/（文件名加 _240s），重渲凿空 ACE 4:06/4:05。album 状态更新逻辑改为替换旧时长。
- **ACE Music 就绪 + 凿空 ACE AB（2026-12-21）**：ACE Music V1 Flash 已下载完成（ace-music-native：decoder-F32 0.69GB、dit-BF16 5.62GB、lm-BF16 3.74GB + json；recipes ready 1/10 → acemusic-cpp / acemusic-flash-bf16）。目录无 .art 文件；早期中断遗留的 Q8_0 `.part`/`.part.pieces`（4.92GB）已移入回收站。用 `render_song.py --engine ace --ab` 跑通 Studio 6.0 API，补《凿空》ACE v1a/v1b（4:00/4:00，192k，seed 1410001/1410002），入册并更新专辑信息；汉卷 ACE AB 现 4/12（出塞/史记/屯田/凿空）。修复 mmss 3:60 舍入、“待补”状态替换逻辑。
- **流程简化落地（2026-12-20）**：①新增 `config/engines.json` 集中配置（引擎路径/端口/模型/API/目录）；`yue_render.py`、`ensure_yue.ps1` 改读它。②新增 `scripts/render_song.py` 一首歌一键：audit → 引擎自检/自启 → 渲染 AB（yue2/ace/music3）→ 192k → 入册只拷 mp3 → 更新专辑信息 → logs/render_log.jsonl；支持 --dry-run/--seed/--album/--version/--no-deliver。③新增 `scripts/verify_albums.py`（192k / AB 覆盖 / 歌词四件套；--write 写 docs/专辑校验报告.md）——全量跑通 issues=0（所有专辑 0 非192k、0 非mp3、0 缺四件套）。④`audit_lyrics.py` 增加多音字/专名易字校验（失败退出码 1）并修 SyntaxWarning。⑤补齐汉卷 8 首 meta（出塞/狼居胥/凿空/牧羊/史记/屯田/循吏/投笔）并同步专辑；补义名-商 4 首四件套（悔/桐宫/雊雉/披甲而战）。注：verify 显示 ACE AB 仅 3/12（汉卷），其余专辑 0；YuE2 AB 缺 义名商《披甲而战》《洪范》、恶名商《剖心》。
- **流程文档同步（2026-12-20）**：已更新 docs/Studio渲染规范.md（新增 §零 当前流程总览：本地 exe/HTTP 直连、不经 MCP；修 8091→8090；入册只放 192k mp3；双引擎配额改 6.0/ACE Studio API）、docs/ACE-Music使用与存储.md、AGENTS.md、docs/歌曲生成规则.md、README.md。当前常驻 8090（YuE2 6.0 yue-server）；Studio 桌面端未开（8791/18087 DOWN）；ACE Music 模型仍在下（ace-music-native，ready 0/10）。
- **Music3 结论 + 双引擎恢复 + 别字版多音字（2026-12-17 晚）**：用户判定 Music3 不好听（只适合自己反复重试），**仍以 ACE + YuE2 为基调**（Music3 不纳入常规）。ACE Music 1 正在 Studio 6.0 下载（`data/native-music-runtimes/models/recipes/ace-music-native/`：decoder F32 0.67GB 完成；dit-BF16.part 5.49GB、lm-BF16.part 3.65GB 仍在写；Q8_0 .part 过期），recipes ready 0/10。别字版多音字修正：EASY 表加 月氏→月支、单于→蝉于、龟兹→丘兹、大宛→大渊、阏氏→焉支；已重生成凿空/出塞/牧羊/投笔四首别字版并同步专辑。
- **Music3 测试成功（2026-12-17）**：通过 Studio 6.0 本地 API（http://127.0.0.1:8791）调用 minimaxmusic-cpp 的 **balanced** 配置（ready=True；~9.16GB 模型）成功出歌：①《循吏》60s 测试跑通（正常版词/中文段标）②《凿空》完整版（别字版词）**128 秒生成 3:00（44.1kHz FLAC）**，已转 192k/48k MP3 → output/history-rock/《凿空》_汉_约前126_张骞_v3a_music3.mp3。API 用法：POST /v1/music/jobs {title, style, lyrics, music_source:{kind:'native',engine:'minimaxmusic-cpp',model:'balanced'}, duration_seconds, seed}；GET /v1/music/jobs/{id} 取 status/song.audio_path。注意：传 duration 无效，须用 duration_seconds；输出在 H:\AI\YuE2-Studio-6.0.0-portable-windows-x64\data\media\<id>.flac（44.1kHz）。ACE Music 模型仍未下载（recipes ace_music ready 0/10）。
- **史记/屯田补 YuE AB（2026-12-17）**：Users checked AB/AB rule——史记/屯田此前只有 ACE AB，已用 YuE 6.0 补 v1a/v1b（史记 3:38/4:15，屯田 4:11/4:12）入册；凿空只有 YuE AB，缺 ACE AB（ACE Music 模型在 Studio 6.0 里尚未下载，H:\AI\acemusic 已删）。Studio 6.0 支持 YuE2 / ACE Music V1 Flash（ACE Music 1）/ MiniMax Music3（+ACE-Step 1.5）；当前 data/models 仅 yue2-cpp + minimaxmusic-cpp
- **YuE 6.0 模型齐全 + 停用 128k（2026-12-17）**：①YuE2-Studio 6.0.0 模型全部到位、无 .part；MiniMax-Music3 五件套（condition_encoder 0.09 + language_model-Q6_K 6.56 + transformer-Q5_K_M 1.58 + rvq_depth_decoder-Q8_0 0.64 + vocoder-F32 0.29 GB）SHA256 全部 OK；yue2-cpp 模型齐；Studio 自带 yue-server 在 18087（8090 为脚本用），engine.log 正常（self-test ok）。②**不再生成 128k mp3**（用户定）：scripts/audio_norm.ps1 已改——mp3 直接转 192k/48k（已是 192k 跳过），不再保留 *_128k.mp3 备份；实测 128k→192k 且只产出 1 个文件
- **YuE2-Studio 6.0.0 默认引擎 + 专辑 192k 清理 + ACE 清理（2026-12-16）**：①默认引擎切换 YuE2-Studio 6.0.0（yue-server 90bbf9a 2026-12-14；ensure_yue.ps1 已改指 6.0）；yue2-cpp 模型已齐（5.11GB），MiniMax-Music3 模型下载不完整（.part：language_model-Q6_K 6.56GB、transformer-Q5_K_M 1.58GB，13:54 起停滞，需在 Studio 里续下载）；②义名-汉卷 12/12 完结：循吏 3:37/4:49、投笔 6:00/4:07（YuE 6.0）；史记/屯田补 ACE v1b（4:25/4:20）；③专辑 `歌曲/` 只存 192kbps MP3：818 个非 MP3 文件 + 134 个非 192k MP3 原件移到 archive\album_cleanup_20261216（134 个已转 192k），全部专辑验证 100% 192k；④ACE 先补完 AB 后停服务并清理：uv-cache→H:\AI\uv-cache、hf-cache→H:\AI\hf-cache（保留 C 盘 junction），删除 H:\AI\acemusic（17.97GB）与 C:\Users\Admin\AppData\Local\acemusic
- **双引擎配额首批执行（2026-12-14）**：汉卷《凿空》3:28/4:39、《牧羊》4:34/5:04 走 YuE2；《史记》4:25、《屯田》4:20 走 ACE（ace_render.py，48k FLAC 原档+192k MP3 均入册）；汉卷 10/12，余 循吏/投笔
- **双引擎配额（2026-12-14 用户定）**：每批 4 首 = **2 首 YuE2 + 2 首 ACE**；《出塞》v2c_ace_v2 获用户认可（ace_render.py 的 clean 模式即按此版做法：去 [Intro] + clean caption + 192k/loudnorm）；新增 scripts/ace_render.py 标准化封装；规范写入 Studio渲染规范 §9.5
- **ACE 存储迁移到 H 盘（2026-12-14）**：C 盘 42.6GB → 0GB（C 可用 29.7→65.7GB）。做法：`%LOCALAPPDATA%\acemusic\runtime`(4.43G)、`%LOCALAPPDATA%\uv\cache`(37.74G)、`%USERPROFILE%\.cache\huggingface`(0.39G) 全部 robocopy /MOVE 到 H:\AI\acemusic\ 对应目录，并在原路径建 **junction**（程序内部绝对路径无需改动）；迁移后 service start 正常、示例 003 出 60s/11.44MB FLAC 验证通过；文档 docs/ACE-Music使用与存储.md
- **ACE 试听结论 + 噪声根因（2026-12-14）**：用户判定「ACE 咬字更好，但人声与曲都有噪音；YuE2 错字多但清晰」。根因=ACE 的 **LM planner 自作主张**：即使描述里写「no gang vocals / no screams / no ad-libs / no narration」，plan 仍写出「ad-libs like 'woo!' and 'yeah!'」「theatrical grit」「spoken-word section」→ 这些即噪音/杂音来源。CLI 无法覆盖 plan（`run` 无 steps/cfg 参数）；HTTP `/api/sessions` 可传 steps/cfg/redo，但外部 POST 一律 failed（缺内部字段）。已产 3 版对照（v2a 原版 / v2b 加禁项 / v2c 去 [Intro] 旁白+纯 pop 描述），全部入册待用户复听
- **ACE Music V1 Flash 可用（2026-12-13）**：安装完成（H:\AI\acemusic，模型 13.49GB = lm 4.42 + dit 5.49 + decoder 0.67 + drafter 2.9）；**首启需编译 LM（约 10 分钟），之后 1-2 分钟**；实测自带示例 007 出 4:18/52MB FLAC，**用《出塞》中文别字版出 4:40 / 48kHz 立体声 FLAC（v2a_ace），全程约 2 分钟**；命令：`acemusic run "<英文style>" --lyrics-file <bz> --duration N --seed S -o out.flac`（`--abc` 可先出谱，`--cover` 可翻唱）
- **ACE Music V1 Flash 接入中（2026-12-13）**：GitHub ACE-Music/ACE-Music-V1-Flash（1653★, Apache-2.0）；Qwen3.5-2B looped transformer + DiT + decoder，48kHz 立体声、最长 10 分钟、30 语言、可 ABC 谱面编辑/翻唱；官方基准 SongBench 6.582 > YuE2 6.494，Q3O 4.791 > 4.682，5090 上首音频 4.4s、3:40 歌 55s（约 8× 实时）。安装位置 H:\AI\acemusic（CLI 已可用，hardware 识别 5090 → bf16+streamed）；`acemusic setup` 因自动装 uv 失败 → 手动部署 uv 0.13.15 到 H:\AI\acemusic\bin 后重跑，正在 `uv sync --extra vllm` 装环境（uv 缓存已 35.6GB），模型目录 H:\AI\acemusic\models 尚未开始下载
- **汉卷 4/12（2026-12-03）**：《安刘》（周勃 607字）《治安》（贾谊 592字）渲完入册；史料 docs/史料/汉 增至 5 篇（+贾谊、卫青）；**新增 scripts/ensure_yue.ps1**（探测 8090 不在则自启 yue-server 并等就绪）——解决引擎长空闲退出问题
- **汉卷开卷（2026-12-03）**：义名-汉定 12 曲（进履/背水/安刘/治安/出塞/狼居胥/凿空/牧羊/史记/屯田/循吏/投笔）、恶名-汉立项 10 曲；史料 docs/史料/汉 起 3 篇（张良/韩信/周勃）；《进履》（张良 581字）《背水》（韩信 682字）渲完入册；注意：yue-server 长空闲会退出，需重启（脚本探测 8090）
- **商史料补齐 + 商/周封面新制（2026-10-23）**：商史料 9 → **27 篇**（新增仲虺/伊陟/巫咸/祖己/盘庚/武丁/太甲/帝乙/武乙/费仲/恶来/崇侯虎/尤浑/妲己/祖甲/阳甲/外壬/成汤）；商/西周四卷封面按新规范各出 1 版（MOSS 底图 + 行楷金属渐变，只写专辑名）
- **战国两卷文案+封面齐备（2026-10-23）**：①义名-战国/恶名-战国 各补 人物事迹 + 专辑文案（六节）+ 每曲文案，四件套完整；②封面各 2 版（MOSS 底图 + 书法体专辑名，只写专辑名）：义名=行楷金/琥珀古铜，恶名=行楷朱砂/琥珀血金，均 1024+800
- **恶名-战国-卷1 完结 10/10（2026-10-23）**：新增《纸上》（赵括 581字）《骄》（齐湣王 561字）《桀宋》（宋康王 530字·标注传说）《降》（后胜 541字）渲完入册；战国两卷共 22 曲全部收官
- **恶名-战国 6/10（2026-10-23）**：新增《谗牧》（郭开 521字）《袖》（郑袖 567字·女声）《靳尚》（551字）渲完入册；余 4 曲：纸上（赵括）/骄（齐湣王）/桀宋（宋康王）/降（后胜）
- **恶名-战国开卷（2026-10-23）**：史料 docs/史料/战国 补 10 篇恶名（赵高/庞涓/张仪/郭开/郑袖/靳尚/赵括/齐湣王/宋康王/后胜）→ 战国共 20 篇；首批《指鹿》（赵高）《妒》（庞涓）《连横》（张仪）过审并渲完入册；余 7 曲待写
- **义名-战国-卷1 完结 12/12（2026-10-23）**：新增《徙木》（商鞅 605字）《治邺》（西门豹 550字）《自荐》（毛遂 592字）渲完入册；史料 docs/史料/战国 补 西门豹/毛遂 → 共 10 篇；全卷 12 曲（求索/击筑/完璧/负荆/围魏/火牛/窃符/下齐/堰/徙木/治邺/自荐）词稿+双抽+四件套齐全
- **战国进度 8/12（2026-10-23）**：新增《窃符》（信陵君 656字）《下齐》（乐毅 560字）《堰》（李冰 555字），全部渲完入册；余 4 曲：徙木（商鞅）/治邺（西门豹）/自荐（毛遂）已写待渲？——实际待写：徙木/治邺/自荐 3 曲 + 名册内 12 曲核算
- **战国进度 5/12（2026-10-23）**：新增《负荆》（廉颇 644字）《火牛》（田单 602字）均渲完入册；8090 引擎曾意外退出（无进程），已重启 3.7 引擎恢复