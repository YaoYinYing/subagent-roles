# Native Levin capabilities and role responsibilities

**English** | [简体中文](levin-native-capabilities_cn.md)

This inventory distinguishes the judgments each role makes from the capabilities Levin provides so that roles can reuse existing tools. The review covered only components shipped with Levin. It excluded custom plugins, skills, and MCP services configured globally or per project, as well as skill directories belonging to other agent clients. Excluding these dependencies does not imply that users should remove or disable them.

## Scope of the review

- The review took place on 2026-12-12.
- The installed build was Levin Harness `2.1123.1`.
- `Contents/Resources/app.asar` had SHA-256 hash `f6e33d08605525e35b950b2eb349cd656ffd88554fddaa9462ec31bfa266840e`.
- The main process file `dist-electron/mainApplication-CPqkNlQo.js` had SHA-256 hash `c153409a52dc260d7565770f3107f6e6a5187b0852a49b7a163f547c44519762`.
- The worker file `dist-electron/agent-service-agent-service-worker-ClxKDPhK.js` had SHA-256 hash `5485c9073881a88f81d20d6051193f442b8ede41790512102b179e562e0d7fca`.
- The review also covered `Contents/Resources/bundled-skills/`, `bundled-plugin-packages/`, and `prompts/domain-tool-usage/molstar.md`.

Static inspection establishes which capabilities and interface contracts the build contains. It cannot establish whether the current user has enabled, authorized, or successfully used them. Even with `extensions:true` and `skills:true`, connectors, script dependencies, and compute environments may still need setup.

REA performed a narrowly scoped static analysis of `package.json`. The behavior described below also draws on code from archive members whose hashes were verified and on bundled documentation. The hashes of two unpacked native SQLite modules differed from those declared in the ASAR. Under `record-and-continue`, both were marked untrusted. The review neither ran these modules nor relied on their output as evidence of functionality.

## Bundled skills

Levin ships seven skills directly under `Contents/Resources/bundled-skills/<name>/SKILL.md`. Check the current directory contents and prerequisites before use.

| Skill | Purpose | Role |
|---|---|---|
| `levin-skill-creator` | Create, update, and validate ordinary user-managed skills | Ada, when a capability explicitly needs maintenance |
| `levin-skill-distiller` | Use Lessons to condense and merge compatible learned Skills | The host handles learning and distillation. Ada does not repeat routine extraction. |
| `levin-workflow-creator` | Create, edit, and synchronize visual workflows and compiled skills in both directions | Ada maintains them. The main agent coordinates execution. |
| `levin-dashboard-creator` | Create templates with defined inputs and generate traceable dashboard results | Florence, with visual conventions from Leonardo |
| `levin-molstar-macro-creator` | Create reusable Mol* macros | Dorothy. Ada handles only macro maintenance or integration issues. |
| `levin-plugin-creator` | Create, deliver, deploy, and validate plugins | Ada handles plugins, Marie runs scientific tasks, and Grace checks compute prerequisites. |
| `pdf` | Read and generate PDFs and check their rendering | Dimitri, Barbara, Henriette, Leonardo, and Mary as needed |

The seven bundled skills do not include general-purpose skills named scientific-writing, scientific-visualization, docx, or pptx. Skills with those names in other clients do not count as bundled Levin capabilities. Verify dependencies such as the PDF toolchain in the actual environment.

## Plugins, MCP, and native tools

`bundled-plugin-packages/catalog-index.json` lists 35 bundled plugins. The review checked each entry against the corresponding archive's `.levin-plugin/plugin.json`. The index had SHA-256 hash `6edc936fc88cb9dfbc349a52cccaed9fdb2e5d3ad0568c92c993f2c9a72d1251`.

Levin distributes these adapters. Their presence implies neither endorsement by the upstream scientific projects nor 35 active MCP connections. Each plugin's usage skill belongs to its own package. Keep those skills separate from the seven directly bundled skills when checking what is enabled.

Start discovery with `load_tool_packs({})` and `tool_search`. If a plugin is missing, look it up in the bundled catalog with `levin_plugin_catalog_list`. Before calling a tool, check its actual schema and verify installation, deployment, runtime, model weights, and platform requirements as applicable. Authorized installation, deployment, and readiness checks are separate operations. Successful registration alone does not establish that a tool runs.

| Native capability | Where to find it | Use and limits |
|---|---|---|
| Knowledge | Host MCP service `levin-knowledge` with `knowledge_search/read/list/collect/manage/maintain` | Dimitri looks up evidence. Other roles can reuse it as needed. Use the wiki for navigation and check specific claims against original sources. No user-defined MCP service is required. |
| Literature and the public web | `literature_search`, `web_search`, `web_fetch`, and the `builtin:web-research` tools `web_source_read` and `source_check` | Bibliographic metadata alone provides neither the full text nor proof of publication status or peer review. Follow the host's current source policy. |
| Mol* | Twelve `molstar:*` packs covering display, selection, measurements, analysis, style, tags, trajectory, export, editing, alignment, prediction, and macros | The active viewer is authoritative for the scene. Refresh state after replacing a structure. Check previews separately from final native exports. Atomic clash checks cannot rule out visual occlusion. |
| Dashboards | `builtin:dashboards` interfaces for templates, generation, opening results, and recovering job tracking | Florence generates results with fixed inputs and template versions. The iframe does not directly access the network, scan files, or poll jobs. Generate a new result for new data. If opening fails, just reopen the existing result. |
| Compute and jobs | `builtin:remote/plugins/background/run-recording/history` | Grace handles environments and resources. Marie runs scientific tasks. The project's SSH host and compute Device may differ. Avoid registering jobs that a plugin has already registered. |
| Visual workflows | `list_workflows`, `read_workflow`, `upsert_workflow`, and related tools | Use these with the workflow creator. Inspect `skill_synced` and run `check_workflow_sync` after editing compiled text. Never overwrite generated files directly in the configuration directory. |
| Subtasks | `builtin:agents` provides `Agent` and interfaces to resume, steer, stop, and list agents | For independent checks, explicitly set `reuse_strategy:"spawn"` and `inherit_context:false`. Use `require_exact_type:true` when needed. `isolated` restricts only external MCP access. After the launch acknowledgment, wait for the host's completion notification to get the result. |

In the worker, lines 73489–73736 list the Mol* and built-in packs, and lines 125398–125522 define the Agent schema. In the main process, lines 167735–167743 cover the Knowledge MCP service. These line numbers apply only to the archive members with the hashes given above.

## Lessons and workflow summaries

Levin manages three distinct kinds of assets.

1. **Lessons** record past experience, decisions, and pitfalls. Use `memory_search` to find them and `session_search` or `memory_read_source` to trace their history when needed. Lessons cannot substitute for Knowledge or original evidence. Use `memory_feedback` only to report actual use and outcomes. Reading a Lesson alone does not count as applying it successfully. Save Lessons through an authorized native interface and avoid creating a second database.
2. **Learned Skills** capture methods that the host can generate, update, archive, and distill from applicable active Lessons. The bundled `levin-skill-distiller` is part of this process. Ada need not repeat extraction and summarization after every task. The general `skill_manage` interface grants no blanket permission to edit skills. Manage versioned learned Skills through the host's settings page or a dedicated controlled interface.
3. **Visual workflows and compiled skills** serve users who explicitly request a workflow on the canvas. Create and maintain them with the workflow creator and native tools. There is no requirement to turn every Lesson into a workflow. The host manages synchronization, versions, and the provenance of generated assets.

This build implements extraction of Lessons from sessions. The normal session initialization path omits `automaticExtraction`, so the corresponding call reports that extraction is disabled. The host has a separate scheduling path for maintaining skills derived from existing Lessons. This evidence cannot confirm that automatic learning has run for the current user, and a disabled path does not mean all learning is disabled.

Maintain Lessons, user Rules, ordinary user-managed skills, learned Skills, and workflows separately. Each has its own state and approval requirements. Do not promote experience into Rules, user profiles, or global prompts without authorization.

In the main process, lines 136777–136953 define the scope of Lesson queries and general skill management. Lines 161850–161951 and 162888–162900 cover conditions for session extraction. Lines 205996–206102 provide dedicated interfaces for learning tasks, and lines 207417–207546 cover learned Skill scheduling and source selection. The bundled `levin-skill-distiller/SKILL.md` explicitly calls for preserving sources, conditions, and validation details.

## Role boundaries

- Warren looks for questions no one has raised. He examines original materials, supplementary tables, and historical records he is authorized to read. Knowledge helps locate materials, and Lessons may point to earlier constraints. Check the originals to see whether conditions have changed. State any limits on coverage when only search summaries are available. Choose other roles as needed. Dimitri checks evidence for a specified question, Niels clarifies an existing question, and Richard generates possible approaches.
- Don assesses needs using authorized access to feedback, interfaces, project records, and Knowledge. First check whether usage data or interview records exist. Distinguish users' own words from analytical assumptions. Planning an evaluation does not enable telemetry or authorize contact with users.
- Ben reuses existing interfaces, design systems, and authorized feedback. First check whether the available tools can render the interface, display images for inspection, and support interaction. Static screenshots can support layout judgments. Keyboard focus and interaction feedback require direct interaction, and user tests need separate records of participation.
- Fred checks the architecture against current code, interfaces, tests, and run records. When consulting Knowledge, check that the documentation matches the actual version. If only released packages or public interfaces are available, state the limits of any inference. A tool catalog alone cannot establish access to source code or successful migration checks.
- Elaine first checks the target version, the project's test entry points, and available isolated environments. Verify the availability of test frameworks, browsers, devices, and continuous integration records individually. Report prior results, tests run during this task, and unexecuted cases separately.
- Michael checks code behavior against the diffs, source files, callers, and tests he may read. Limit conclusions to the patch when that is all that is available. Permission to read changes grants no authority to modify branches, publish comments, or merge code.
- Albert reflects on work at milestones. A review does not automatically trigger saving Lessons or distilling skills.
- Ada maintains capabilities and integrations that native learning does not cover. She avoids repeating routine Lesson extraction or overwriting assets generated by the host.
- John uses Knowledge, the public web, and source code for low-level performance engineering and analysis of Linux kernel mechanisms. Verify compilers, debuggers, profilers, kernel tracing tools, and target hardware separately. This inventory cannot establish their readiness as built-in capabilities. Grace provides evidence about environments and resources. Marie specifies the domain requirements.
- Elias assesses reactions using Knowledge, original publications, and available molecular information tools. The bundled catalog alone cannot confirm access to proprietary reaction databases, reaction prediction services, or quantum chemistry engines. Elias interprets the chemical evidence. Marie runs assigned analyses. Check tools and environments separately.
- Walter and David consult Knowledge, the literature, and available structure resources as needed. Check quantum chemistry engines, protein design models, structure prediction runtimes, and model versions separately. Verify tool readiness through the actual interfaces and target environment.
- Max interprets biochemical evidence using structure entries, validation reports, and the locations of objects in Mol*. Manfred reuses original data and fitting records. A viewer image alone cannot establish local model quality. Check data coverage and the analysis environment before recalculating.
- Jacques consults Knowledge and original sources to verify molecular entities, annotation versions, and evidence of regulation. Stanley can work directly from a research question to clarify design logic and evaluation criteria. For troubleshooting, he checks authorized experimental records and original images as needed. Verify whether the actual interfaces can parse specialized maps and sequencing files. State the limitations of exported summaries when those are the only materials available. Do not automatically upload unpublished materials or save them in Lessons.
- Florence maintains current status and links to results. Temporary progress updates, TODOs, and individual polling results stay out of Lessons.
- Henriette can use Knowledge to locate originals and the bundled `pdf` skill to check exports as needed. Check support for editing, rendering, and version history in other formats separately. Maintain the project document index separately from Lessons. Organizing files does not automatically import them into the knowledge base.
- Rachel compares the target draft directly with authorized samples of the author's revisions. Mary checks page proofs as needed. The role identifier `humanizer` requires no local skill of the same name at runtime. Samples do not automatically become long-term memories or learning material.
- Hedy, Margaret, and Gottfried can check original documents from the relevant authorities on the public web and inspect documents with the bundled `pdf` skill as needed. First determine which materials may be shared and with whom. Keep undisclosed technical details and personal information out of search queries. These capabilities provide no patent database subscriptions, registration system accounts, electronic seals, or authority to act on a user's behalf.
- Dorothy builds scenes and Rosalind independently inspects them. Both use actual Mol* state and images.
- Edwin prefers the external [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) configured by the user. This interface is separate from the bundled inventory above. Check tools and permissions against the instructions for the current deployment. An adapter may expose `preflight`, `scene_info`, `run_blender_script`, `capture_viewport`, and `export_scene`. A direct upstream connection may expose `get_addon_status`, `get_scene_info`, `execute_blender_code`, and `look`. Use only the interfaces exposed in the current session.
- Leonardo and Barbara reuse available dashboards, PDFs, and links to original outputs. They make no assumptions about additional writing or drawing skills.

Source restrictions in role prompts guide behavior. They cannot enforce access controls. The host configuration and the current call determine which tools are available and whether the agent can connect and act.
