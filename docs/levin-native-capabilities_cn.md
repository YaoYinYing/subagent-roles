# Levin 原生能力与角色接入

[English](levin-native-capabilities.md) | **简体中文**

此清单用于区分角色判断与宿主能力，避免重复建设。核对范围仅限 Levin 应用随包内容，不包含用户全局／项目自定义插件、skill、MCP，也不包含其他 agent 客户端的技能目录。排除依赖不表示应删除或禁用用户组件。

## 核对范围

- 核对日期：2026-12-12。
- 安装构建：Levin Harness `2.1123.1`。
- `Contents/Resources/app.asar` SHA-256：`f6e33d08605525e35b950b2eb349cd656ffd88554fddaa9462ec31bfa266840e`。
- 主进程成员：`dist-electron/mainApplication-CPqkNlQo.js`，SHA-256 `c153409a52dc260d7565770f3107f6e6a5187b0852a49b7a163f547c44519762`。
- worker 成员：`dist-electron/agent-service-agent-service-worker-ClxKDPhK.js`，SHA-256 `5485c9073881a88f81d20d6051193f442b8ede41790512102b179e562e0d7fca`。
- 另核对 `Contents/Resources/bundled-skills/`、`bundled-plugin-packages/` 和 `prompts/domain-tool-usage/molstar.md`。

以上是静态能力与接口约定，不证明当前用户已启用、授权或实际运行成功。`extensions:true`、`skills:true` 也不保证连接器、脚本依赖或计算环境就绪。

REA 对 `package.json` 做了范围明确的静态分析；下文行为映射另外依据经过成员哈希核对的代码与随包说明。ASAR 的两个 unpacked SQLite 原生模块有声明哈希与实际字节不一致，已按 `record-and-continue` 标为不可信；本次未执行这些模块，也不依赖其执行结果证明功能。

## 随包 skill

以下七个 skill 直接位于 `Contents/Resources/bundled-skills/<name>/SKILL.md`；使用时仍检查当前目录和前提。

| skill | 用途 | 对应角色 |
|---|---|---|
| `levin-skill-creator` | 创建、更新、验证用户管理的普通 skill | Ada，明确需要能力维护时使用 |
| `levin-skill-distiller` | 以 Lessons 为依据压缩、合并兼容的 learned Skills | 宿主学习／蒸馏机制；Ada 不重复日常抽取 |
| `levin-workflow-creator` | 可视工作流与编译 skill 的创建、修改和双向同步 | Ada，主 agent 安排流程执行 |
| `levin-dashboard-creator` | 带输入约定的模板与可追溯 dashboard 结果 | Florence，Leonardo 提供视觉约定 |
| `levin-molstar-macro-creator` | 可复用的 Mol* 宏 | Dorothy；Ada 只处理宏维护或集成问题 |
| `levin-plugin-creator` | 插件创建、交付、部署与验证流程 | Ada；科学执行由 Marie，计算条件由 Grace |
| `pdf` | PDF 读取、生成与渲染检查 | Dimitri、Barbara、Henriette、Leonardo、Mary，按需使用 |

这七个 skill 中没有通用的 scientific-writing、scientific-visualization、docx 或 pptx。不能将其他客户端的同名技能当作 Levin 随包能力。PDF 工具链等依赖需要实际检查。

## 插件、MCP 与原生工具

`bundled-plugin-packages/catalog-index.json` 包含 35 个随包插件，已与各归档的 `.levin-plugin/plugin.json` 逐对象核对。索引 SHA-256：`6edc936fc88cb9dfbc349a52cccaed9fdb2e5d3ad0568c92c993f2c9a72d1251`。

这些是随 Levin 发放的适配器，不表示其上游科学项目为它背书，也不表示 35 个 MCP 已连接。插件自己的 usage skill 属于插件载荷，不与直接随包的七个 skill 混为当前已启用清单。

能力发现从 `load_tool_packs({})`、`tool_search` 开始。缺少插件时用 `levin_plugin_catalog_list` 查随包目录；实际调用前分别核对安装、部署、runtime、权重／平台等前提与真实 schema。授权安装、部署、就绪检查是不同操作，不以注册成功代替运行成功。

| 原生能力 | 可定位入口 | 接入与限制 |
|---|---|---|
| Knowledge | 宿主 MCP `levin-knowledge`：`knowledge_search/read/list/collect/manage/maintain` | Dimitri 查证据；其他角色按需复用。Wiki 用于导航，具体主张用原文核对；不依赖用户自定义 MCP |
| 文献与公开网络 | `literature_search`、`web_search`、`web_fetch`；`builtin:web-research` 的 `web_source_read`、`source_check` | 文献元数据不是全文、出版状态或同行评审证明；遵循宿主当前来源政策 |
| Mol* | 十二组 `molstar:*` pack，涵盖 display、selection、measurements、analysis、style、tags、trajectory、export、editing、alignment、prediction、macros | 当前 viewer 是场景权威。替换结构后刷新状态；预览检查与正式原生导出分开。原子 clash 不证明没有视觉遮挡 |
| Dashboard | `builtin:dashboards` 的模板、生成、打开与追踪恢复接口 | Florence 生成输入和模板版本冻结的结果。iframe 不直接联网、扫描文件或轮询作业；新数据生成新结果，打开失败只重开 |
| 计算与作业 | `builtin:remote/plugins/background/run-recording/history` | Grace 处理环境与资源，Marie 处理科学执行。项目 SSH host 与计算 Device 可不同；插件已登记的作业不重复登记 |
| 可视工作流 | `list_workflows`、`read_workflow`、`upsert_workflow` 等 | 与 workflow creator 配合。核对 `skill_synced`，改编译文本后 `check_workflow_sync`；不要直接覆盖配置目录中的生成文件 |
| 子任务 | `builtin:agents`：`Agent`、续派、引导、停止与列表接口 | 独立检查显式 `reuse_strategy:"spawn"`、`inherit_context:false`，必要时 `require_exact_type:true`；`isolated` 仅限制外部 MCP。启动回执不是结果，等待宿主完成通知 |

相关代码位置：worker 第 73489–73736 行是 Mol* 与 builtin pack 目录，第 125398–125522 行是 Agent schema；主进程第 167735–167743 行是 Knowledge 宿主 MCP。行号仅适用于上述成员哈希。

## 经验教训与工作流总结

需要区分三类资产：

1. **Lessons：**已有过程经验、决策和陷阱。`memory_search` 用于查找，必要时 `session_search`、`memory_read_source` 追溯历史；不能替代 Knowledge 或原始证据。`memory_feedback` 只反馈真实应用与实际结果，阅读不算应用成功。保存使用当前授权下的原生入口，不写第二套数据库。
2. **Learned Skills：**宿主可基于适用的 active Lessons 生成、更新、归档和蒸馏方法。随包 `levin-skill-distiller` 是这套机制的一部分，不需要 Ada 在每个任务后重复抽取总结。通用 `skill_manage` 不授予任意技能写权限；版本化 learned Skills 遵循宿主设置页或专用受控入口。
3. **可视工作流与编译 skill：**用户明确需要画布流程时，用 workflow creator 和原生工具创建／维护；它不是每条 Lesson 必须转化成的产物。同步、版本和生成来源由宿主管理。

当前构建实现了会话经验抽取，但普通会话初始化路径没有传入 `automaticExtraction`，相应调用会返回未启用。已有 Lessons 的技能维护又是独立调度路径。因此只能说宿主有这些机制；不能承诺当前用户的自动学习已运行，也不能把某条路径未启用理解成全部学习停用。

Lessons、用户 Rules、用户管理的普通 skill、learned Skill 与 workflow 分别维护，不混用状态或审批约定，不把经验擅自提升为 Rules、用户画像或全局 prompt。

相关代码：主进程第 136777–136953 行定义经验查询与通用技能维护边界，第 161850–161951、162888–162900 行涉及会话抽取条件，第 205996–206102 行是学习任务专用入口，第 207417–207546 行是学习技能调度与来源选择。随包 `levin-skill-distiller/SKILL.md` 明确保留来源、条件和验证。

## 角色边界调整

- Warren 用获准读取的原件、附表和历史记录寻找尚未提出的问题。Knowledge 帮助定位材料，Lessons 可提示旧约束，回到原文核实条件是否改变。只读到检索摘要时说明覆盖限制。Dimitri 按指定问题查证，Niels 澄清已有疑问，Richard 发散候选路线，按需择用。
- Don 通过获准访问的反馈、界面、项目记录和 Knowledge 评估需求。先确认是否真有使用数据或访谈记录，区分用户原话和分析假设。制定效果评估计划不自动开启埋点或授权联系用户。
- Ben 复用现有界面、设计系统和获准使用的反馈。先核对渲染、看图和操作能力。静态截图可支持布局判断，键盘焦点和交互反馈需要实际操作，用户测试需要单独的参与记录。
- Fred 依据当前代码、接口、测试和运行记录核查架构。查阅 Knowledge 时核对文档与实际版本。只有已发布包或公开接口时注明推断范围，不能凭工具目录声称已访问源码或完成迁移验证。
- Elaine 先核对目标版本、项目测试入口和可用的隔离环境。测试框架、浏览器、设备与持续集成记录逐项确认可用性。报告区分已有结果、本次实跑和未执行用例。
- Michael 通过获准查阅的差异、源文件、调用方和测试核对代码行为。只有补丁时限定审阅结论。读取变更不附带修改分支、发布评论或合并代码的权限。
- Albert 做阶段反思，不在每次复盘后自动写经验或蒸馏技能。
- Ada 补充原生学习未覆盖的能力与集成维护，不重复日常 Lessons 抽取或覆盖宿主生成资产。
- John 结合 Knowledge、公开网络和源码资料开展底层性能工程及 Linux 内核机制分析；编译器、调试器、profiler、内核追踪工具与目标硬件是需要核对的运行条件，不是本次应用清单已经证明就绪的内置能力。Grace 提供环境与资源证据，Marie 提供领域契约。
- Elias 使用 Knowledge、原始文献及实际可用的分子信息入口支持反应判断；不能将随包能力目录当作已接入专有反应数据库、反应预测服务或量子化学引擎的证明。Elias 解释化学证据，Marie 执行受派分析，工具与环境另行核对。
- Walter 和 David 按需通过 Knowledge、文献和可用的结构入口查证。量化引擎、蛋白设计模型、结构预测运行时及模型版本均需另行核对。底层工具是否就绪由实际接口和目标环境确认。
- Max 可结合结构条目、验证报告和 Mol* 中的对象定位解释生化证据，Manfred 复用原始数据及拟合记录。查看器画面不能证明局部模型质量，重算前另查数据覆盖与分析环境。
- Jacques 通过 Knowledge 和原文核对分子对象、注释版本与调控证据。Stanley 可直接从研究问题梳理设计逻辑和判据，排错时按需核对获准读取的实验记录和原始图像。专业图谱和测序文件能否解析须按实际接口确认。仅有导出摘要时标明限制，未公开材料不自动上传或写入 Lessons。
- Florence 维护当前状态与成果入口，不将临时进度、TODO 或每次轮询写成 Lessons。
- Henriette 可通过 Knowledge 定位原文，按需使用随包 `pdf` 核对导出件。其他格式的编辑、渲染和版本历史需要另查实际能力。项目文档索引与 Lessons 分开维护，整理文件不自动导入知识库。
- Rachel 直接对照目标稿和获准使用的作者修订样本，Mary 按需校对清样。`humanizer` 是角色标识，运行时无需本机同名 skill。样本不自动转为长期记忆或学习材料。
- Hedy、Margaret 和 Gottfried 可通过公开网络核对主管机关原文，按需使用随包 `pdf` 检查文书。先确认材料可传递的范围，检索词不得透露未公开技术或个人信息。上述能力不提供专利数据库订阅、登记系统账户、电子签章或代办权限。
- Dorothy、Rosalind 使用真实 Mol* 状态和图像，分别负责制作与独立检查。
- Edwin 优先使用用户已配置的外部 [MCP for Blender](https://github.com/ahujasid/mcp-for-blender)。该接口独立于上述随包清单。按当前部署的使用说明核对工具和权限。适配器可能提供 `preflight`、`scene_info`、`run_blender_script`、`capture_viewport` 和 `export_scene`，上游直连可能提供 `get_addon_status`、`get_scene_info`、`execute_blender_code` 和 `look`。仅使用当前会话已暴露的那组接口。
- Leonardo、Barbara 复用实际可用的 dashboard、PDF 和原始成果入口，不假定存在额外写作或绘图技能。

角色提示词中的来源范围是行为约定，不是权限隔离。是否实际挂入某个工具、是否具备连接和操作权限，仍由宿主配置和当前调用决定。
