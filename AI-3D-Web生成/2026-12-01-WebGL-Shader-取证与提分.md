# WebGL 渲染提分：公开 Shader 实拍、断网复跑和受控整合

日期：2026-12-01 · 角色：`topics` · 项目：`大模型小游戏`。这是已确认专题的归档，未宣称发布到未定位的技术站 S。其他可借鉴的案例留在本地取证清单，不把镜像数据重打包给产品。

## 可移植的方法

1. **先把画质翻译成证据，而不是特效清单。** 接触和半影要同接收平面、近远对照且能移动；PBR 要同底色、定曝光/摄像机、隔离粗糙度和旋转环境；粒子要看事件出现和收束、控制区不被照亮、主体不被遮。截图指标不代替真人、真机、时序或发布分。
2. **把相同名字拆成三样证据。** 保存公开响应与依赖字节及各自哈希；上游镜像、断网复跑分别开新上下文；另用无请求替换的 Chromium 到公网实际渲染。两次镜像配对要同必需资源清单；公网直拍至少同入口字节、同一个实际绘制程序，并保留原图，不混报三种覆盖。
3. **抓真实帧。** 链接顶点＋片元的身份、正数绘制和默认缓冲原生 PNG 同时记录。检查源、截图和扩展版 GLSL；拒绝另一案例、同一回执重用、重复路径、无绘制、CSS 背景与画后清屏。输出至少分为案例数、去重程序组合数及失败数，不把宏变体或数量说成独立算法。
4. **整合改动最少、作用最明确的一层。** 这次本地体素候选复用既有 PCSS 和 PBR，新增远雾边界、冷暖光区、微粗糙度与受深度遮挡的少量氛围点；不加载整套上游模型或反射后期。锁机位和曝光，在公开和留出机位逐个关闭效果，再在真实桌面 GPU 运行相同重组。保住主体和帧节奏比堆更多特效优先。
5. **发布独立关闸。** 有改进的是像素和时间证据；补到一份证据不等于相同条件下提升一档。原 53 是证据下限、91 是靶值，新构建不能继承旧分。Neon 录像 12 帧只有诊断数据，无同题锁，不回答 91 的高低。

## 样本与复算

- 项目内 `out/render-score/shader-study/`：168 个尝试，161 个镜像/断网配对，157 个公网直拍/断网配对，130 个配对共同程序组合。`index.html` 是离线筛选图鉴，原始证据分别在 `strict-inventory.json` 和 `direct-inventory.json`。案例与实际 Shader 留项目，以 SHA 查找，避免 KB 重复占空间。
- `python render-score/shader-study/strict_study.py --mode verify` 纯回读；`python render-score/shader-study/direct_capture.py --jobs 4` 只读公开页；`python -m unittest discover -s render-score/shader-study -v` 跑正反例。舞台方案见 `.scratch/voxel-render-uplift/review.md`；策略约束与半影、局部反馈和帧时在同一页。
- 方法源自已复现的错配事故：`$AGENT_SINK_ROOT/inbox/2026-12-01/20261201-103744-codex-1c18d1-webgl-screenshot-receipt-identity/entry.md`。

## Agent 可直接使用的素材入口

| 入口 | 本次验证与实际用法 | 权利与限制 |
|---|---|---|
| [Three.js Examples](https://threejs.org/examples/) / [r187](https://github.com/mrdoob/three.js/tree/r187) | 111 个严格配对。定位 `shadowmap_pcss`、`materials_physical_clearcoat`、`points_dynamic`、`postprocessing_unreal_bloom`，然后打开每项回执的具体资源列表。 | Three.js r187 的 MIT 文本只作代码许可参考。案例 `tonemapping` 里的 Venice mask 是另行标注的素材；不能继承 MIT。研究用 r187 不代表产品运行时能无改动替换。 |
| [WebGL2 Fundamentals](https://webgl2fundamentals.org/) | 50 个严格配对。距离 `exp2` 雾、硬影反例、GPU 粒子和离屏纹理案例便于精确改一项。 | 保存上游固定版本的 BSD-3-Clause 许可；引用媒体与数据另查。 |
| [Poly Haven API](https://polyhaven.com/our-api) | 实测 `GET https://api.polyhaven.com/files/aerial_rocks_02` 返回 200。给请求有效的唯一 User-Agent；从 `Diffuse.1k.jpg`、`Rough.1k.jpg`、`nor_gl.1k.jpg` 等条目取 URL，核对体积与哈希。适合可微的地表/HDRI。 | [素材许可](https://polyhaven.com/license) 与 live API 条件分开；具体素材范围以该页为准。用 live API 的产品遵守来源标注要求；不拿站点展示图当任意 CC0 资产。 |
| [ambientCG API v2](https://docs.ambientcg.com/api/v2/) | 实测 `GET https://ambientcg.com/api/v2/full_json?id=Concrete034&include=downloadData` 返回 200；从 `foundAssets[].downloadFolders.default` 找清单，选 1K-JPG 样本，保存包内文件列表、来源和 digest。 | 本次 API JSON 没有 `license` 字段，须另核[官方许可页](https://docs.ambientcg.com/license/)与具体资产，不根据 API 缺省值断言。 |
| [Khronos ClearCoatTest](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/ClearCoatTest) | 原仓库文件可访问，适合验证渲染器是否真的处理 `KHR_materials_clearcoat`，而非当同款艺术资产。 | 单个样本 README 明载 Analytical Graphics, Inc. 与 CC BY 4.0。引入时保留署名；其他样本逐个查。 |
| [LYGIA](https://github.com/patriciogonzalezvivo/lygia) | 原仓库 `LICENSE.md` 可读；优先借鉴采样、滤波和色彩处理，先记录子模块的版本与依赖。 | 本次回读是 Prosperity Public License 3.0.0，不按 MIT 批量复制，不得以此视为可随商用游戏一体分发。 |
| [ShaderToy](https://www.shadertoy.com/) | 从本机匿名访问 `/howto`、`/api` 都返回 403，未绕过。若有本人可访问、可复用的具体条目，通过官方/作者路径获取源码和授权，再枚举 `Image`／Buffer A–D、`mainImage`、`iTime`、`iResolution`、`iChannel`、纹理采样与反馈 ping-pong。 | 运行公开不等于有权转载。逐条保留作者、原地址、授权及外部纹理/音频；无具体授权则只记网址、现象和可独立实现的机制。移植接口参照 [Godot GLSL 说明](https://docs.godotengine.org/en/stable/tutorials/shaders/converting_glsl_to_godot_shaders.html)。 |

资源准入最小字段：上游 URL / 作者 / 版本 / 单件许可原文 / 原件哈希 / 风险或署名 / 预计画质贡献 / 画质档 / 离线复跑命令。未知许可可以留参考，不进入游戏包。此轮没有将整例标为可再分发。
