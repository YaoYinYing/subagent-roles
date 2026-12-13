# Levin Harness 科研协作角色

十四个以科学家名字命名的 subagent、主 agent 调度指令，以及可复用的调度 skill。按任务需要选择角色，不把全部角色串成固定流水线。

## 角色与致敬对象

角色以人物名命名，致敬对象在表中列出全名。点击角色名可查看完整的 Levin 配置与提示词。

| 角色（配置） | 定位 | 致敬对象 | 主要职责 |
|---|---|---|---|
| [Dimitri](roles/dimitri-researcher.md) | Researcher | Dmitri Mendeleev | 检索、核对和综合证据 |
| [Marie](roles/marie-specialist.md) | Specialist | Marie Curie | 专业子任务的实现与验证 |
| [Albert](roles/albert-reviewer.md) | Reviewer | Albert Einstein | 重要节点复盘与策略纠偏 |
| [Alan](roles/alan-project-auditor.md) | Auditor | Alan Turing | 在独立上下文中核验成果 |
| [Niels](roles/niels-conceptualizer.md) | Conceptualizer | Niels Bohr | 澄清问题、概念与候选解释 |
| [Richard](roles/richard-brainstormer.md) | Brainstormer | Richard Feynman | 发散新想法、替代路线及最小探索 |
| [Grace](roles/grace-compute-systems-engineer.md) | Compute Systems Engineer | Grace Hopper | 计算资源、环境、投递与系统性能 |
| [John](roles/john-low-level-performance-engineer.md) | Low-level Performance Engineer | John von Neumann | C/C++、CUDA、Fortran、汇编、Linux 内核与底层算法优化 |
| [Leonardo](roles/leonardo-visualization-designer.md) | Visualization Designer | Leonardo da Vinci | 视觉表达、通用图表及一致性 |
| [Dorothy](roles/dorothy-molstar-visualiser.md) | MolstarVisualizer | Dorothy Hodgkin | Mol* 场景与结构可视化生成 |
| [Rosalind](roles/rosalind-molstar-inspector.md) | MolstarInspector | Rosalind Franklin | 结构对应与实际视觉表达检查 |
| [Florence](roles/florence-dashboard-steward.md) | Dashboard Steward | Florence Nightingale | dashboard 实施、信息维护与跟进 |
| [Ada](roles/ada-workflow-engineer.md) | Skill & Workflow Engineer | Ada Lovelace | 补充原生机制未覆盖的能力集成与评测 |
| [Barbara](roles/barbara-paper-narrative-editor.md) | Paper Narrative Editor | Barbara McClintock | 论文贡献、论证顺序及图组职责 |

角色文件包括 YAML 配置头和提示词正文。文件名以人物名开头，配置中的 `name` 是 Levin 的角色标识；安装时按 `name` 命名，避免重复身份。工具开关和其他配置需要结合本机能力使用。

### 关键分工

- **Niels 与 Richard：**Niels 澄清问题、概念与解释框架；Richard 发散新想法和替代路线，按需要择用。
- **Albert 与 Alan：**Albert 在重要节点复盘方法与策略；Alan 在独立上下文中核验指定成果和证据。
- **Marie、Grace 与 John：**Marie 负责领域方法和应用实现，Grace 负责计算资源、运行环境与系统性能，John 负责底层算法、代码、编译及 Linux 内核机制分析。跨层优化由主 agent 明确负责人，复用基线并验证正确性与实际收益。

## 与 Levin 原生能力结合

这套角色默认只依赖应用随包提供或已核实官方来源的插件、skill 和 MCP，排除本机用户自定义能力及其他客户端的技能。来源排除不意味着删除或禁用用户已有组件；实际权限仍由宿主控制。

已依据 Levin Harness 2.1123.1 的应用包核对七个直接随包 skill、35 个插件归档及 Knowledge、Mol*、dashboard、workflow 和子任务接口。能力随包存在不代表已启用或运行就绪，使用前仍需发现并核对真实 schema。

Levin 自带 Lessons 与学习技能维护／蒸馏机制，也有可视工作流和编译 skill 的同步功能。Albert 不重复日常经验抽取，Ada 聚焦维护缺口，Florence 保持当前进度与长期经验分离。具体来源、限制和角色映射见 [原生能力说明](docs/levin-native-capabilities.md)。

## 目录

```text
roles/                              十四个 Levin agent Markdown 配置
scripts/install_agents.py            本机角色与调度规则同步脚本
skills/levin-agent-orchestration/    调度 skill
tests/                              同步脚本回归测试
docs/                               原生能力范围与角色接入说明
main-agent-orchestration.md          完整主 agent 调度指令
backups/                            本机备份，Git 忽略
installation-latest.json             本机安装记录，Git 忽略
```

## 模型设置保留

模板中的 `model`、`modelConfigId` 保留 key 并置空，表示模板不指定模型。

**同步已有 agent 时，必须保留本机这两个字段的原值和存在状态，不能用模板空值覆盖。** 原本缺少的字段继续保持缺少；新建角色才使用模板空值。只有用户明确要求修改模型配置时，才改变已有设置。

新建 agent 可使用完整文件。手动更新已有 agent 时，先保留模型字段，再更新其余内容；仅更新提示词时，复制第二个 `---` 后的正文。脚本同步会自动保留这两个字段。

## 本机同步

安装脚本面向 macOS 的 Levin 用户数据目录，默认位置为 `~/Library/Application Support/Levin Harness/`。需要 Python 3.8+、Ruby 标准库 YAML，以及已经存在的 Levin `agents/` 目录和 `rules-memory/store.sqlite`。

在仓库根目录执行：

```bash
python3 scripts/install_agents.py
```

脚本会验证 `roles/` 下的十四份配置，备份已有角色和受影响的用户规则，保留本机模型字段后同步角色，并将完整调度指令按长度拆分为 personal 用户规则。其他角色配置和正文会按模板更新。

用户规则通过该脚本已验证的 `rules-memory/store.sqlite` 表结构写入；这是依赖 Levin 版本的本机实现，不是通用公开 API。应用升级后应先核对兼容性。脚本不改写 `config.json`，也不会重启 Levin 或刷新活动实例。

备份保存在 `backups/`，本次安装记录位于 `installation-latest.json`。这些文件可能包含本机路径和模型设置，均已在 `.gitignore` 中排除。回退时仅恢复对应角色或规则，保留后续有效修改，不用旧的完整数据库覆盖当前数据库。

## 调度与 skill

主 agent 使用 [main-agent-orchestration.md](main-agent-orchestration.md)。其中区分 Albert 的过程复盘与 Alan 的独立验收，并约定交接、唯一负责人、可视化协作和停止条件。

调度 skill 入口为 [SKILL.md](skills/levin-agent-orchestration/SKILL.md)。安装或导入时使用整个 `skills/levin-agent-orchestration/` 文件夹；角色同步脚本不安装该 skill。skill 配置头只需 `name` 和 `description`，不使用 agent 的模型字段。

可用请求：

```text
使用 levin-agent-orchestration，为当前任务选择必要角色，明确交付与检查范围，并复用已完成工作。
```

实际调用以宿主可用的角色与工具为准。提示词本身不能提供后台监控、消息书签、视觉能力或上下文隔离。更新文件也不表示活动实例已经采用新指令；需要明确续派纠偏，或保存检查点后使用新实例。首轮独立检查须由调用方式保证新上下文。

## 验证

```bash
python3 -B -m unittest discover -s tests -v
```

测试覆盖模型字段保留、缺失字段状态、新建角色、重复键拒绝及临时目录中的完整同步；完整同步测试使用隔离的 SQLite 数据库，不改写本机 Levin 配置。这些检查不代表各角色已经完成模型行为或 Levin 界面的端到端验收。

角色分工借鉴了本地 Claude Science 0.1.73 中的角色和 skill 工作流。Ada 与 Barbara 是本项目设计的角色，不表示该应用包含同名内置 agent。
