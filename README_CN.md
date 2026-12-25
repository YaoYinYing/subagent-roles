# Levin Harness 与 Claude 科研协作角色

[English](README.md) | **简体中文**

本仓库提供 36 个 subagent，以及主 agent 调度指令和配套 skill。角色以名字致敬科学家、发明家和其他领域的杰出人物。主 agent 根据任务选择角色，每份成果只指定一位写入者。

## Magpie 资源库

在 **资源库 → 子代理 → 添加** 中选择从仓库导入，粘贴下面的中文目录链接。预览后勾选需要的角色和目标客户端，再确认导入。

```text
https://github.com/YaoYinYing/subagent-roles/tree/main/magpie/cn
```

[英文目录](https://github.com/YaoYinYing/subagent-roles/tree/main/magpie/en) · [中文目录](https://github.com/YaoYinYing/subagent-roles/tree/main/magpie/cn)

每个目录包含 36 个子代理。只粘贴一个语言目录的完整链接，仓库根目录包含多套同名模板。已通过脚本安装同名 Claude 角色时，避免向同一客户端重复分发。更新请沿用原链接，核对预览中的本地编辑与重名提示。也可直接选本地目录。维护者修改角色后运行 `python3 scripts/magpie_roles.py` 重新生成。

## Claude Code 与 Claude Desktop

**直接下载 Claude 插件**　[中文版 ZIP](https://github.com/YaoYinYing/subagent-roles/releases/latest/download/subagent-roles-cn.zip) · [English ZIP](https://github.com/YaoYinYing/subagent-roles/releases/latest/download/subagent-roles-en.zip)

在 Claude Desktop 的 **Customize → Plugins** 上传一个 ZIP 即可，无需解压或运行脚本。以下命令适用于从源码构建或安装本机 Code 角色。

在仓库根目录使用 Python 3.9+ 运行以下命令。Windows 可把 `python3` 换成 `py -3`。

```sh
python3 scripts/claude_roles.py --language cn --install
```

- **Claude Code 和 Desktop 本地 Code** 共用用户级 `~/.claude/agents/` 和 `~/.claude/skills/role-team/`，设置了 `CLAUDE_CONFIG_DIR` 时使用该目录。新建会话，输入「请用 tim 子代理检查这个页面」或 `/role-team` 加任务。角色以小写人名标识，沿用宿主默认模型与权限。切换英文用 `--language en`。安装器通过 `.subagent-roles.json` 记录文件摘要，遇到同名不同内容或用户改动会停止。
- **Desktop Cowork** 在 Customize 中上传 `dist/subagent-roles-cn.zip`。去掉 `--install` 可只构建插件。两种语言使用同一插件名，只选一版。上传会保存到 Claude 账号，可能同步至 Code。若两种来源同时出现，同一任务只调用一份。
- **普通 Chat** 可以用插件中的 `role-team` 技能读取角色参考文件，在当前会话应用指定角色的方法。这里没有独立子代理，不能声称完成隔离审计。

插件从公开角色模板生成，不读取 Levin 用户配置。角色不附带 MCP 服务或额外权限。以下 Levin 安装说明独立适用。参考 [Claude 子代理](https://code.claude.com/docs/en/sub-agents) 和 [Claude 插件](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)。

## 角色与致敬对象

按角色名的英文字母 A–Z 升序排列；致敬对象列出中英文姓名，并以一句话介绍主要贡献。点击角色名查看配置，点击“资料”查看介绍依据。

| 角色（配置） | 定位 | 致敬对象与主要贡献 | 主要职责 |
|---|---|---|---|
| [Ada](role_cn/ada-workflow-engineer.md) | Skill & Workflow Engineer | 艾达·洛夫莱斯（Ada Lovelace）<br>为分析机编写伯努利数计算算法，是早期程序设计的重要先驱。 [资料](https://hsm.ox.ac.uk/node/2750441) | 补充原生机制未覆盖的能力集成与评测 |
| [Alan](role_cn/alan-project-auditor.md) | Auditor | 艾伦·图灵（Alan Turing）<br>提出图灵机模型，为可计算性理论和现代计算机科学奠定基础。 [资料](https://plato.stanford.edu/entries/turing/) | 在独立上下文中核验成果 |
| [Albert](role_cn/albert-reviewer.md) | Reviewer | 阿尔伯特·爱因斯坦（Albert Einstein）<br>提出狭义相对论，并用光量子假说解释光电效应。 [资料](https://www.uzh.ch/en/researchinnovation/excellence/nobelprize/einstein.html) | 重要节点复盘与策略纠偏 |
| [Barbara](role_cn/barbara-paper-narrative-editor.md) | Paper Narrative Editor | 芭芭拉·麦克林托克（Barbara McClintock）<br>通过玉米遗传学研究发现转座元件，揭示遗传因子能够在基因组中移动。 [资料](https://www.cshl.edu/personal-collections/barbara-mcclintock/) | 论文贡献、论证顺序及图组职责 |
| [Ben](role_cn/ben-ui-ux-designer.md) | UI/UX Designer | 本·施奈德曼（Ben Shneiderman）<br>提出直接操纵界面的设计原则，并发明了展示层级数据的矩形树图。 [资料](https://www.cs.umd.edu/~ben/about.html) | 设计操作路径、界面布局和组件状态，制作原型，验证交互与无障碍体验 |
| [David](role_cn/david-protein-designer.md) | Protein Design Specialist | 戴维·贝克（David Baker）<br>发展计算蛋白设计方法，用于设计具有新结构和功能的蛋白质。 [资料](https://www.cs.washington.edu/people/faculty/baker-david/) | 良性蛋白设计、候选筛选与验证规划 |
| [Dimitri](role_cn/dimitri-researcher.md) | Researcher | 德米特里·门捷列夫（Dmitri Mendeleev）<br>建立系统性的元素周期表，并成功预测当时尚未发现元素的性质。 [资料](https://www.rsc.org/news/2019/january/finding-the-periodic-table) | 检索、核对和综合证据 |
| [Don](role_cn/don-product-manager.md) | Product Manager | 唐纳德·诺曼（Donald A. Norman）<br>推动以人为中心的设计，将认知科学用于改善人们使用日常产品的体验。 [资料](https://jacobs.ucsd.edu/people/profile/donald-norman) | 分析需求与用户反馈，建议版本优先级和范围，明确验收场景与效果评估方法 |
| [Dorothy](role_cn/dorothy-molstar-visualiser.md) | MolstarVisualizer | 多萝西·霍奇金（Dorothy Hodgkin）<br>运用 X 射线晶体学解析青霉素和维生素 B12 等重要分子的结构。 [资料](https://www.oumnh.ox.ac.uk/learn-dorothy-crowfoot-hodgkin) | Mol* 场景与结构可视化生成 |
| [Edwin](role_cn/edwin-blender-specialist.md) | Blender Specialist | 埃德温·卡特穆尔（Edwin Catmull）<br>开创纹理映射技术，并与吉姆·克拉克共同提出 Catmull–Clark 细分曲面算法。 [资料](https://awards.acm.org/binaries/content/assets/press-releases/2020/march/turing-award-2019.pdf#page=2) | 可编辑的 Blender 三维场景、自动化、动画、渲染与导出核验 |
| [Elaine](role_cn/elaine-software-test-engineer.md) | Software Test Engineer | 伊莱恩·韦尤克（Elaine Weyuker）<br>推动软件测试研究，在工业实践中比较不同测试方法的效果和成本。 [资料](https://www.computer.org/profiles/elaine-weyuker) | 复现缺陷，设计和执行功能与回归测试，补充自动化用例并报告未测范围 |
| [Elias](role_cn/elias-organic-reaction-chemist.md) | Organic Reaction Chemist | 伊莱亚斯·詹姆斯·科里（Elias James Corey）<br>发展有机合成的理论与方法，推动复杂有机分子的系统化合成设计。 [资料](https://www.harvard.edu/about/history/nobel-laureates/chemistry/) | 有机反应机理、选择性、条件、逆合成与失败分析 |
| [Florence](role_cn/florence-dashboard-steward.md) | Dashboard Steward | 弗洛伦斯·南丁格尔（Florence Nightingale）<br>推动现代护理改革，并以统计分析和数据可视化促进医疗卫生改进。 [资料](https://rss.org.uk/news-publication/news-publications/2020/general-news/rss-unveils-florence-nightingale-bicentenary-celeb/) | dashboard 实施、信息维护与跟进 |
| [Fred](role_cn/fred-software-architect.md) | Software Architect | 小弗雷德里克·布鲁克斯（Frederick P. Brooks Jr.）<br>领导 IBM System/360 和 OS/360 项目，在《人月神话》中总结大型软件工程的经验。 [资料](https://www.siggraph.org/remembering/remembering-frederick-p-brooks-jr/) | 软件架构设计与评审、模块边界、接口契约、状态归属、兼容迁移与故障恢复 |
| [Gottfried](role_cn/gottfried-legal-analyst.md) | Legal Analyst | 戈特弗里德·威廉·莱布尼茨（Gottfried Wilhelm Leibniz）<br>曾参与美因茨罗马民法的修订，发展了沿用至今的微积分记号。 [资料](https://mathshistory.st-andrews.ac.uk/Biographies/Leibniz/) | 合同起草与审改、权属与许可分析、合规核查和争议准备 |
| [Grace](role_cn/grace-compute-systems-engineer.md) | Compute Systems Engineer | 格蕾丝·霍珀（Grace Hopper）<br>开发早期编译器，并推动 COBOL 等高级编程语言的设计与普及。 [资料](https://president.yale.edu/biography-grace-murray-hopper) | 计算资源、环境、投递与系统性能 |
| [Hedy](role_cn/hedy-patent-drafter.md) | Patent Drafter | 海蒂·拉玛（Hedy Lamarr）<br>与乔治·安泰尔共同发明了采用跳频技术的无线通信系统。 [资料](https://www.invent.org/inductees/hedy-lamarr) | 专利技术交底、权利要求书、说明书、修改依据核对与审查意见答复草拟 |
| [Henriette](role_cn/henriette-document-manager.md) | Document Manager | 亨丽埃特·阿夫拉姆（Henriette Avram）<br>主导开发机读编目格式（MARC），让图书馆能够以电子方式交换书目记录。 [资料](https://www.loc.gov/loc/lcib/0605/avram.html) | 文档编目、版本溯源、跨文档引用维护与归档交接 |
| [Jacques](role_cn/jacques-molecular-biologist.md) | Molecular Biologist | 雅克·莫诺（Jacques Monod）<br>与弗朗索瓦·雅各布共同提出操纵子模型，解释一组基因如何协调表达。 [资料](https://www.pasteur.fr/en/about-us/jacques-monod-1910-1976) | 分子遗传学、核酸代谢与表达调控，辨析从分子到表型的因果证据 |
| [John](role_cn/john-low-level-performance-engineer.md) | Low-level Performance Engineer | 约翰·冯·诺依曼（John von Neumann）<br>推动存储程序计算机架构的发展，为现代计算机设计奠定重要基础。 [资料](https://www.ias.edu/ideas/electronic-computer-project) | C/C++、CUDA、Fortran、汇编、Linux 内核与底层算法优化 |
| [Justin](role_cn/justin-methods-instructor.md) | Tutorial Writer & Methods Instructor | 贾斯汀·莱姆库尔（Justin A. Lemkul）<br>编写 GROMACS 教程，用可复现的练习教授蛋白质分子动力学模拟。 [资料](https://doi.org/10.1021/acs.jpcb.4c04901) | 教程写作、方法教学、实操答疑与结果解读 |
| [Leonardo](role_cn/leonardo-visualization-designer.md) | Visualization Designer | 列奥纳多·达·芬奇（Leonardo da Vinci）<br>以绘画、解剖研究和工程设计跨越艺术与科学，留下大量观察与发明手稿。 [资料](https://www.vam.ac.uk/articles/leonardo-da-vincis-notebooks) | 视觉表达、通用图表及一致性 |
| [Manfred](role_cn/manfred-biophysicist.md) | Biophysicist | 曼弗雷德·艾根（Manfred Eigen）<br>发展了弛豫测量方法，使研究者能够测定极快化学反应的速率。 [资料](https://www.mpinat.mpg.de/643737/portrait) | 生物物理测量与模拟的定量分析、动力学、热力学、构象分布与模型可靠性 |
| [Margaret](role_cn/margaret-software-copyright.md) | Software Copyright Registration Specialist | 玛格丽特·汉密尔顿（Margaret Hamilton）<br>带领团队开发阿波罗计划的机载飞行软件，推动软件工程理念的普及。 [资料](https://science.nasa.gov/people/margaret-hamilton/) | 中国大陆软著登记申请、程序与文档鉴别材料编排、版本核对及补正 |
| [Marie](role_cn/marie-specialist.md) | Specialist | 玛丽·居里（Marie Curie）<br>开拓放射性研究，并与皮埃尔·居里共同发现钋和镭。 [资料](https://www.sciencehistory.org/education/scientific-biographies/marie-sklodowska-curie/) | 专业子任务的实现与验证 |
| [Mary](role_cn/mary-proofreader.md) | Proofreader | 玛丽·萨默维尔（Mary Somerville）<br>通过阐释拉普拉斯的著作普及数学天文学，并撰文说明各物理学科之间的联系。 [资料](https://royalsociety.org/about-us/who-we-are/diversity-inclusion/influential-british-women-science/) | 中英双语校对、术语与引用一致性检查、作者待确认项 |
| [Max](role_cn/max-biochemist-structural-biologist.md) | Biochemist & Structural Biologist | 马克斯·佩鲁茨（Max Perutz）<br>用 X 射线晶体学解析血红蛋白的三维结构，揭示其四个亚基和血红素的空间排列。 [资料](https://www.nobelprize.org/uploads/2018/06/perutz-lecture.pdf#page=13) | 结合生化测量和局部结构证据解释结合、催化、变构与组装机制 |
| [Michael](role_cn/michael-code-reviewer.md) | Code Reviewer | 迈克尔·费根（Michael E. Fagan）<br>在 IBM 开创软件设计和代码的正式审查方法，帮助团队及早发现缺陷。 [资料](https://userweb.cs.txstate.edu/~rp31/papersSQ/Fagan76.pdf) | 沿调用路径审阅代码变更，指出缺陷位置、触发条件与实际影响 |
| [Niels](role_cn/niels-conceptualizer.md) | Conceptualizer | 尼尔斯·玻尔（Niels Bohr）<br>提出玻尔原子模型，以量子化轨道解释原子结构与光谱。 [资料](https://nbi.ku.dk/english/www/niels/bohr/bohratomet/) | 澄清问题、概念与候选解释 |
| [Rachel](role_cn/rachel-humanizer.md) | Humanizer | 蕾切尔·卡森（Rachel Carson）<br>在《寂静的春天》中向公众阐明滥用农药对人类和野生动物的危害。 [资料](https://www.fws.gov/history-of-fws) | 参照作者改稿习惯润色中英文原稿，改善语气、节奏和衔接，保留事实与限定条件 |
| [Richard](role_cn/richard-brainstormer.md) | Brainstormer | 理查德·费曼（Richard Feynman）<br>发展量子电动力学，并以费曼图简化粒子相互作用的计算。 [资料](https://calteches.library.caltech.edu/4564/1/E%26S_Summer.2012.online.pdf#page=10) | 发散新想法、替代路线及最小探索 |
| [Rosalind](role_cn/rosalind-molstar-inspector.md) | MolstarInspector | 罗莎琳德·富兰克林（Rosalind Franklin）<br>以 DNA 的 X 射线衍射研究，为双螺旋结构的确定提供关键证据。 [资料](https://www.kcl.ac.uk/people/rosalind-franklin) | 结构对应与实际视觉表达检查 |
| [Stanley](role_cn/stanley-molecular-cloning-specialist.md) | Molecular Cloning Specialist | 斯坦利·诺曼·科恩（Stanley Norman Cohen）<br>与赫伯特·博耶共同开创重组 DNA 克隆技术，推动了现代生物技术的发展。 [资料](https://iti.stanford.edu/profiles/stanley-cohen) | 辅助分子克隆实验设计与排错，比较方案，梳理对照与判据，分析异常并核对样本和报告 |
| [Tim](role_cn/tim-frontend-engineer.md) | Frontend Engineer | 蒂姆·伯纳斯-李（Tim Berners-Lee）<br>1989 年在欧洲核子研究中心发明万维网。 [资料](https://home.cern/science/computing/the-birth-of-the-web/) | 实现生产界面、客户端状态与接口接入，验证浏览器行为和性能 |
| [Walter](role_cn/walter-quantum-chemist.md) | Quantum Chemist | 沃尔特·科恩（Walter Kohn）<br>发展密度泛函理论，为电子结构计算奠定基础。 [资料](https://news.ucsb.edu/1998/011168/royal-swedish-academy-sciences-awards-1998-nobel-prize-chemistry-walter-kohn-ucsb) | 电子结构方法、反应路径与 QM/MM 建模验证 |
| [Warren](role_cn/warren-opportunity-scout.md) | Opportunity Scout | 沃伦·巴菲特（Warren Buffett）<br>通过长期投资与跨行业资本配置，推动伯克希尔·哈撒韦从纺织企业转型为多元化控股公司。 [资料](https://www.berkshirehathaway.com/letters/2014ltr.pdf#page=29) | 从容易忽略的细节中发现尚未提出的问题、潜在需求和机会，指出如何核实 |

角色文件包括 YAML 配置头和提示词正文。文件名以人物名开头，配置中的 `name` 是 Levin 的角色标识；安装时按 `name` 命名，避免重复身份。工具开关和其他配置需要结合本机能力使用。

### 关键分工

- Ben 设计交互与原型，Leonardo 定义图表编码和共享配色，Florence 负责 dashboard 页面与跟进，Fred 决定跨模块契约，Marie 负责上游服务与领域逻辑，Tim 实现生产界面与客户端接入。
- **Don** 明确要解决的用户问题与验收标准，**Ben** 设计用户如何完成操作，**Fred** 评估跨模块的实现方案。例如，断线后应能找回原任务是产品要求，如何显示待确认状态和恢复入口是交互问题，怎样识别原任务并防止重复提交是架构问题。
- **Elaine** 用受控测试复现故障，**Michael** 从代码变更中定位原因。例如，Elaine 可以模拟回执丢失并核对重连后的提交次数，Michael 可以查明哪个分支把查询改成了重新提交。按需要择一，Marie 的自测已经回答问题时无需追加检查。
- **Elias 与 Marie／Dimitri：**Elias 负责反应化学判断，Marie 负责受派的分析与计算执行，Dimitri 负责系统性资料研究；局部文献由 Elias 直接核对，避免重复工作。
- **Max** 解释结构细节能否说明生化功能，**Manfred** 判断测量或模拟能否确定物理参数。例如，曲线能否支持某个速率常数交 Manfred，局部构象能否解释速率变化交 Max。Mol* 制图与画面检查仍分别交 Dorothy、Rosalind。
- **Stanley** 从实验构思阶段就能参与，梳理要回答的问题、对照的作用及判断标准。结果异常时，他比较可能的解释并指出最值得先核查的证据。**Jacques** 负责基因表达、调控和表型之间的机制解释。
- **Walter 与 David** 可协作处理良性酶研究。Walter 评估电子态、模型和能量。David 将适用结果与结构和功能证据结合，用于筛选蛋白候选。Grace 负责算力与环境，Marie 负责受派实现。
- **Edwin** 负责 Blender 工程，优先使用已配置的 [MCP for Blender](https://github.com/ahujasid/mcp-for-blender)。Dorothy 负责 Mol* 场景，Leonardo 维护跨成果视觉规范。
- **Henriette、Barbara 与 Florence** 共用同一份文档入口。Henriette 管理来源、版本与附件，Barbara 组织稿件论证，Florence 在 dashboard 上跟进进度与决定。
- **Rachel** 根据目标读者和作者自己的改稿样本润色行文。**Mary** 查错并核对术语、数字与引用的一致性。只要求润色时，由 Rachel 直接交稿。
- **Hedy** 负责专利交底与申请草稿，**Margaret** 负责软著登记与补正。**Gottfried** 处理合同、权属、许可和合规问题。例如，准备软件登记材料交 Margaret，判断能否公开仓库交 Gottfried。各角色按需核对法域和适用日期，起草不包含对外提交。
- **Justin** 把方法和已验证的工作流程整理成供读者实作的教程。领域专家负责方法判断，Ada 维护可执行的 skill 和 workflow。
- **Warren** 从原始材料里寻找值得追问的现象。比如，报告都导出成功了，为什么换人复算时还要补传参数表？**Dimitri** 核对记录能支持哪些结论，**Niels** 澄清归档成功和可复算的区别，**Richard** 为选定目标构思不同做法。按当前问题选人，四者无需依次调用。 Warren 的灵感来自[巴菲特回忆自己逐家阅读数百家铁路公司资料的经历](https://www.youtube.com/watch?v=v4T1oknATGU&t=62s)。
- **Albert 与 Alan：**Albert 在重要节点复盘方法与策略；Alan 在独立上下文中核验指定成果和证据。
- **Marie、Grace 与 John：**Marie 负责领域方法和应用实现，Grace 负责计算资源、运行环境与系统性能，John 负责底层算法、代码、编译及 Linux 内核机制分析。跨层优化由主 agent 明确负责人，复用基线并验证正确性与实际收益。

## 与 Levin 原生能力结合

这套角色默认只依赖应用随包提供或已核实官方来源的插件、skill 和 MCP，排除本机用户自定义能力及其他客户端的技能。来源排除不意味着删除或禁用用户已有组件；实际权限仍由宿主控制。

已依据 Levin Harness 2.1123.1 的应用包核对七个直接随包 skill、35 个插件归档及 Knowledge、Mol*、dashboard、workflow 和子任务接口。能力随包存在不代表已启用或运行就绪，使用前仍需发现并核对真实 schema。

Levin 自带 Lessons 与学习技能维护／蒸馏机制，也有可视工作流和编译 skill 的同步功能。Albert 不重复日常经验抽取，Ada 聚焦维护缺口，Florence 保持当前进度与长期经验分离。具体来源、限制和角色映射见 [中文原生能力说明](docs/levin-native-capabilities_cn.md)或[英文版](docs/levin-native-capabilities.md)。

## 目录

```text
role/                               36 个英文 Levin agent 配置（主要版本）
role_cn/                            36 个中文 Levin agent 配置（本机默认安装）
README.md                           English documentation
README_CN.md                        中文说明
scripts/install_agents.py            本机角色与调度规则同步脚本
skills/levin-agent-orchestration/    英文调度 skill
skills_cn/levin-agent-orchestration/ 中文调度 skill
tests/                              同步脚本回归测试
docs/                               中英文原生能力说明
main-agent-orchestration.md          英文主 agent 调度指令
main-agent-orchestration_cn.md       中文主 agent 调度指令（默认）
backups/                            本机备份，Git 忽略
installation-latest.json             本机安装记录，Git 忽略
```

## 模型设置保留

模板中的 `model`、`modelConfigId` 保留 key 并置空，表示模板不指定模型。

**同步已有 agent 时，必须保留本机这两个字段的原值和存在状态，不能用模板空值覆盖。** 原本缺少的字段继续保持缺少；新建角色才使用模板空值。只有用户明确要求修改模型配置时，才改变已有设置。

新建 agent 可使用完整文件。手动更新已有 agent 时，先保留模型字段，再更新其余内容；仅更新提示词时，复制第二个 `---` 后的正文。脚本同步会自动保留这两个字段。

## 本机同步

需要 Python 3.8+ 和已有的 Levin 用户数据目录。以下命令从 GitHub 下载并运行当前安装器，默认安装中文角色及主 agent 调度规则。

**macOS / Linux**

```bash
python3 -c "import urllib.request; u='https://raw.githubusercontent.com/YaoYinYing/subagent-roles/main/scripts/install_agents.py'; exec(compile(urllib.request.urlopen(u, timeout=30).read(), u, 'exec'), {'__name__':'__main__','__file__':'install_agents.py'})" --download
```

**Windows PowerShell**

```powershell
py -3 -c "import urllib.request; u='https://raw.githubusercontent.com/YaoYinYing/subagent-roles/main/scripts/install_agents.py'; exec(compile(urllib.request.urlopen(u, timeout=30).read(), u, 'exec'), {'__name__':'__main__','__file__':'install_agents.py'})" --download
```

可在命令末尾添加 `--language en`、`--app-data "路径"` 或 `--agents-only`。一行安装的备份与记录保存在 Levin 数据目录下的 `subagent-roles/`。默认按平台查找 Levin 数据目录，分别为 macOS 的 `~/Library/Application Support/Levin Harness`、Windows 的 `%APPDATA%\Levin Harness` 和 Linux 的 `${XDG_CONFIG_HOME:-~/.config}/levin-harness`。自定义配置使用 `--app-data`。

### 从本地仓库安装

在仓库根目录执行：

```bash
python3 scripts/install_agents.py
```

默认安装中文角色和中文调度规则。以下命令将两者一起切换为英文。

```bash
python3 scripts/install_agents.py --language en
```

本地和一行安装均可用 `--language cn` 切回中文。安装器会移除语言导航，并停用本安装器生成的多余旧规则片段。安装记录中的 `rules_language` 和 `rules_source` 标明规则语言与文件。[调度 skill](#调度与-skill) 仍需单独导入。

如果 Levin 使用自定义用户数据目录，用 `--app-data` 指定该目录。

```bash
python3 scripts/install_agents.py --app-data "/path/to/Levin profile"
```

完整安装要求 Levin 已初始化 `rules-memory/store.sqlite`。若脚本报告规则库缺失或不兼容，请核对提示中的路径，并用目标配置启动 Levin。需要先安装角色文件、跳过主 agent 调度规则时，使用 `--agents-only`。运行输出和安装记录会标明 `rules_status: skipped`。

```bash
python3 scripts/install_agents.py --agents-only
```

脚本默认验证并安装 `role_cn/` 下的 36 份中文配置，备份已有角色和受影响的用户规则，保留本机模型字段后同步角色，并将完整调度指令按长度拆分为 personal 用户规则。其他角色配置和正文会按模板更新。

用户规则通过该脚本已验证的 `rules-memory/store.sqlite` 表结构写入；这是依赖 Levin 版本的本机实现，不是通用公开 API。应用升级后应先核对兼容性。脚本不改写 `config.json`，也不会重启 Levin 或刷新活动实例。

备份保存在 `backups/`，本次安装记录位于 `installation-latest.json`。这些文件可能包含本机路径和模型设置，均已在 `.gitignore` 中排除。回退时仅恢复对应角色或规则，保留后续有效修改，不用旧的完整数据库覆盖当前数据库。

## 调度与 skill

主 agent 使用[中文调度指令](main-agent-orchestration_cn.md)或[英文调度指令](main-agent-orchestration.md)。两版均涵盖角色选择、交接、复盘与独立验收。

选择一种语言，将对应的整个 `levin-agent-orchestration/` 文件夹导入 Levin。

| 版本 | 导入目录 |
|---|---|
| [简体中文](skills_cn/levin-agent-orchestration/SKILL.md) | `skills_cn/levin-agent-orchestration/` |
| [English](skills/levin-agent-orchestration/SKILL.md) | `skills/levin-agent-orchestration/` |

两版共用技能名 `levin-agent-orchestration` 和相同的角色标识，同一份 Levin 配置只需导入其中一版。角色同步脚本不会安装或更新 skill。两版 skill 的配置头均只包含 `name` 和 `description`。

可用请求：

```text
使用 levin-agent-orchestration，为当前任务选择必要角色，明确交付与检查范围，并复用已完成工作。
```

实际调用以宿主可用的角色与工具为准。提示词本身不能提供后台监控、消息书签、视觉能力或上下文隔离。更新文件也不表示活动实例已经采用新指令；需要明确续派纠偏，或保存检查点后使用新实例。首轮独立检查须由调用方式保证新上下文。

## 验证

```bash
python3 -B -m unittest discover -s tests -v
```

测试核对双语角色链接、排列顺序、两版 skill 的入口和调度标识，并覆盖模型字段保留、缺失字段状态、新建角色、重复键拒绝和语言选择。完整同步测试使用临时目录和隔离的 SQLite 数据库，不改写本机 Levin 配置。这些检查未覆盖实际模型行为或 Levin 界面。

角色分工借鉴了本地 Claude Science 0.1.73 中的角色和 skill 工作流。Ada 与 Barbara 是本项目设计的角色，不表示该应用包含同名内置 agent。
