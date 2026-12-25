# Research Collaboration Roles for Levin Harness and Claude

**English** | [简体中文](README_CN.md)

This repository includes 36 subagents, a main-agent orchestration guide, and a reusable skill. Role names honor scientists, inventors, and influential figures in other fields. The main agent selects roles by task and assigns one writer to each deliverable.

## Magpie Library

Open **Library → Subagents → Add**, choose repository import and paste the English folder URL below. Preview the list, select roles and destination clients, then import.

```text
https://github.com/YaoYinYing/subagent-roles/tree/main/magpie/en
```

[English folder](https://github.com/YaoYinYing/subagent-roles/tree/main/magpie/en) · [Chinese folder](https://github.com/YaoYinYing/subagent-roles/tree/main/magpie/cn)

Each folder contains 36 subagents. Use one language folder. The repository root includes multiple sets with overlapping names. Avoid distributing duplicate roles to a client already managed by the Claude installer. Reuse the same URL for updates and review local edits and name conflicts before importing. Local folders also work. Maintainers can regenerate both folders with `python3 scripts/magpie_roles.py` after editing roles.

## Claude Code and Claude Desktop

**Download the Claude plugin**　[English ZIP](https://github.com/YaoYinYing/subagent-roles/releases/latest/download/subagent-roles-en.zip) · [简体中文 ZIP](https://github.com/YaoYinYing/subagent-roles/releases/latest/download/subagent-roles-cn.zip)

Upload one ZIP in Claude Desktop under **Customize → Plugins**. No extraction or script is needed. The commands below are for building from source or installing local Code roles.

Run from the repository root with Python 3.9+. On Windows, substitute `py -3` for `python3`.

```sh
python3 scripts/claude_roles.py --language en --install
```

- **Claude Code and local Desktop Code** use user agents under `~/.claude/agents/` and the skill under `~/.claude/skills/role-team/`, respecting `CLAUDE_CONFIG_DIR`. Start a new session and ask “Use the tim subagent to check this page” or invoke `/role-team` with a task. Roles use lowercase first names and host defaults for model and permissions. Use `--language cn` for Chinese (the default). The installer records hashes in `.subagent-roles.json` and stops on conflicting or edited files.
- **Desktop Cowork** accepts the built `dist/subagent-roles-en.zip` through Customize. Omit `--install` to build only. Both languages use the same plugin name. Choose one. Uploading saves the plugin to your Claude account and may sync to Code. Use only one copy per task if both are listed.
- **Chat** can use the plugin’s `role-team` skill to read a role reference and apply its method in the current conversation. Chat has no independent subagents and cannot perform an isolated audit this way.

The plugin uses public templates without reading Levin user settings. It provides no MCP servers or additional permissions. The Levin installation instructions below are separate. See [Claude subagents](https://code.claude.com/docs/en/sub-agents) and [Claude plugins](https://support.claude.com/en/articles/13837440-use-plugins-in-claude).

## Roles and honorees

Roles are listed by name in ascending A–Z order. Each honoree has a one-sentence contribution summary. Click a role name for its configuration and prompt, or a source link for the biographical reference.

| Role (configuration) | Specialization | Honoree and contribution | Responsibilities |
|---|---|---|---|
| [Ada](role/ada-workflow-engineer.md) | Skill & Workflow Engineer | Ada Lovelace<br>Wrote an algorithm for computing Bernoulli numbers on the Analytical Engine, becoming a pioneer of programming. [Source](https://hsm.ox.ac.uk/node/2750441) | Maintain capability integrations and evaluate changes beyond native learning. |
| [Alan](role/alan-project-auditor.md) | Auditor | Alan Turing<br>Introduced the Turing machine model, laying foundations for computability theory and computer science. [Source](https://plato.stanford.edu/entries/turing/) | Independently audit artifacts and supporting evidence. |
| [Albert](role/albert-reviewer.md) | Reviewer | Albert Einstein<br>Developed special relativity and explained the photoelectric effect through the light-quantum hypothesis. [Source](https://www.uzh.ch/en/researchinnovation/excellence/nobelprize/einstein.html) | Reflect on methods and strategy at consequential milestones. |
| [Barbara](role/barbara-paper-narrative-editor.md) | Paper Narrative Editor | Barbara McClintock<br>Discovered transposable elements through maize genetics, showing that genetic elements can move within a genome. [Source](https://www.cshl.edu/personal-collections/barbara-mcclintock/) | Organize manuscript contributions, arguments, and figure roles. |
| [Ben](role/ben-ui-ux-designer.md) | UI/UX Designer | Ben Shneiderman<br>Formulated principles for direct manipulation interfaces and invented treemaps to display hierarchical data. [Source](https://www.cs.umd.edu/~ben/about.html) | Design accessible user flows, layouts, and component states. Prototype and check key interactions. |
| [David](role/david-protein-designer.md) | Protein Design Specialist | David Baker<br>Developed computational methods for designing proteins with new structures and functions. [Source](https://www.cs.washington.edu/people/faculty/baker-david/) | Set benign protein design criteria, assess candidates, and plan validation. |
| [Dimitri](role/dimitri-researcher.md) | Researcher | Dmitri Mendeleev<br>Developed a systematic periodic table and successfully predicted properties of undiscovered elements. [Source](https://www.rsc.org/news/2019/january/finding-the-periodic-table) | Retrieve, verify, and synthesize evidence. |
| [Don](role/don-product-manager.md) | Product Manager | Donald A. Norman<br>Advanced human-centered design and helped product teams apply cognitive science to everyday user experiences. [Source](https://jacobs.ucsd.edu/people/profile/donald-norman) | Prioritize user needs, scope releases, define acceptance scenarios, and evaluate product outcomes. |
| [Dorothy](role/dorothy-molstar-visualiser.md) | MolstarVisualizer | Dorothy Hodgkin<br>Used X-ray crystallography to determine structures of important molecules including penicillin and vitamin B12. [Source](https://www.oumnh.ox.ac.uk/learn-dorothy-crowfoot-hodgkin) | Build Mol* scenes and produce structural visualizations. |
| [Edwin](role/edwin-blender-specialist.md) | Blender Specialist | Edwin Catmull<br>Pioneered texture mapping and co-developed Catmull–Clark subdivision surfaces with Jim Clark. [Source](https://awards.acm.org/binaries/content/assets/press-releases/2020/march/turing-award-2019.pdf#page=2) | Build editable Blender scenes, automate 3D work, and verify renders, animations, and exports. |
| [Elaine](role/elaine-software-test-engineer.md) | Software Test Engineer | Elaine Weyuker<br>Advanced software testing research by comparing the effectiveness and cost of testing methods in industrial settings. [Source](https://www.computer.org/profiles/elaine-weyuker) | Reproduce defects, design and run regression tests, and document failures and coverage gaps. |
| [Elias](role/elias-organic-reaction-chemist.md) | Organic Reaction Chemist | Elias James Corey<br>Developed the theory and methodology of organic synthesis, advancing systematic design of complex molecules. [Source](https://www.harvard.edu/about/history/nobel-laureates/chemistry/) | Assess organic mechanisms, selectivity, conditions, retrosynthesis, and failed reactions. |
| [Florence](role/florence-dashboard-steward.md) | Dashboard Steward | Florence Nightingale<br>Advanced nursing reform and used statistics and data visualization to improve healthcare. [Source](https://rss.org.uk/news-publication/news-publications/2020/general-news/rss-unveils-florence-nightingale-bicentenary-celeb/) | Implement dashboards, maintain information, and track work. |
| [Fred](role/fred-software-architect.md) | Software Architect | Frederick P. Brooks Jr.<br>Led IBM’s System/360 and OS/360 projects and drew on those experiences to write *The Mythical Man-Month*. [Source](https://www.siggraph.org/remembering/remembering-frederick-p-brooks-jr/) | Design and review module boundaries, interface contracts, state ownership, migration, and recovery. |
| [Gottfried](role/gottfried-legal-analyst.md) | Legal Analyst | Gottfried Wilhelm Leibniz<br>Worked on revising Roman civil law for Mainz and developed notation still used in differential and integral calculus. [Source](https://mathshistory.st-andrews.ac.uk/Biographies/Leibniz/) | Draft and review contracts, assess ownership, licensing and compliance, and prepare for disputes. |
| [Grace](role/grace-compute-systems-engineer.md) | Compute Systems Engineer | Grace Hopper<br>Developed early compilers and helped design and popularize high-level languages including COBOL. [Source](https://president.yale.edu/biography-grace-murray-hopper) | Investigate compute resources, environments, submission, and system performance. |
| [Hedy](role/hedy-patent-drafter.md) | Patent Drafter | Hedy Lamarr<br>Co-invented a frequency-hopping radio communication system with George Antheil. [Source](https://www.invent.org/inductees/hedy-lamarr) | Draft invention disclosures, claims, specifications, and responses to office actions. Trace claims to the original disclosure. |
| [Henriette](role/henriette-document-manager.md) | Document Manager | Henriette Avram<br>Led the development of Machine-Readable Cataloging (MARC), enabling libraries to exchange bibliographic records electronically. [Source](https://www.loc.gov/loc/lcib/0605/avram.html) | Identify authoritative versions, maintain document links and provenance, and prepare archives and handoffs. |
| [Jacques](role/jacques-molecular-biologist.md) | Molecular Biologist | Jacques Monod<br>Developed the operon model with François Jacob to explain how groups of genes are regulated together. [Source](https://www.pasteur.fr/en/about-us/jacques-monod-1910-1976) | Interpret molecular genetics and gene regulation, tracing evidence from nucleic acids to proteins and phenotypes. |
| [John](role/john-low-level-performance-engineer.md) | Low-level Performance Engineer | John von Neumann<br>Advanced stored-program computer architecture, helping establish the basis of modern computer design. [Source](https://www.ias.edu/ideas/electronic-computer-project) | Optimize algorithms, C/C++, CUDA, Fortran, assembly, and Linux kernel interactions. |
| [Justin](role/justin-methods-instructor.md) | Tutorial Writer & Methods Instructor | Justin A. Lemkul<br>Authored GROMACS tutorials that teach protein molecular dynamics through reproducible exercises. [Source](https://doi.org/10.1021/acs.jpcb.4c04901) | Write hands-on tutorials, teach methods, and explain troubleshooting and result interpretation. |
| [Leonardo](role/leonardo-visualization-designer.md) | Visualization Designer | Leonardo da Vinci<br>Connected art and science through painting, anatomy, and engineering, leaving extensive observational and invention notebooks. [Source](https://www.vam.ac.uk/articles/leonardo-da-vincis-notebooks) | Design coherent visuals, general charts, and cross-artifact consistency. |
| [Manfred](role/manfred-biophysicist.md) | Biophysicist | Manfred Eigen<br>Developed relaxation methods for measuring the rates of extremely fast chemical reactions. [Source](https://www.mpinat.mpg.de/643737/portrait) | Interpret biophysical measurements and simulations, assess kinetic and thermodynamic models, and quantify uncertainty. |
| [Margaret](role/margaret-software-copyright.md) | Software Copyright Registration Specialist | Margaret Hamilton<br>Led the team that developed Apollo’s onboard flight software and helped popularize software engineering. [Source](https://science.nasa.gov/people/margaret-hamilton/) | Prepare software copyright registrations and corrections for mainland China, matching forms and deposits to the actual release. |
| [Marie](role/marie-specialist.md) | Specialist | Marie Curie<br>Pioneered radioactivity research and jointly discovered polonium and radium with Pierre Curie. [Source](https://www.sciencehistory.org/education/scientific-biographies/marie-sklodowska-curie/) | Implement and validate bounded specialist tasks. |
| [Mary](role/mary-proofreader.md) | Proofreader | Mary Somerville<br>Made mathematical astronomy more accessible through her exposition of Laplace’s work and explained the connections among the physical sciences. [Source](https://royalsociety.org/about-us/who-we-are/diversity-inclusion/influential-british-women-science/) | Proofread Chinese and English manuscripts, preserve scientific meaning, and flag discrepancies for the author. |
| [Max](role/max-biochemist-structural-biologist.md) | Biochemist & Structural Biologist | Max Perutz<br>Used X-ray crystallography to resolve the three-dimensional structure of hemoglobin and the arrangement of its four subunits and heme groups. [Source](https://www.nobelprize.org/uploads/2018/06/perutz-lecture.pdf#page=13) | Relate biochemical measurements to local structural evidence for binding, catalysis, allostery, and assembly. |
| [Michael](role/michael-code-reviewer.md) | Code Reviewer | Michael E. Fagan<br>Pioneered formal inspections of software designs and code at IBM to help teams find defects early. [Source](https://userweb.cs.txstate.edu/~rp31/papersSQ/Fagan76.pdf) | Trace code changes through their callers and report concrete defects with locations, triggers, and consequences. |
| [Niels](role/niels-conceptualizer.md) | Conceptualizer | Niels Bohr<br>Proposed the Bohr atomic model, using quantized orbits to explain atomic structure and spectra. [Source](https://nbi.ku.dk/english/www/niels/bohr/bohratomet/) | Clarify questions, concepts, and candidate explanations. |
| [Rachel](role/rachel-humanizer.md) | Humanizer | Rachel Carson<br>Explained in *Silent Spring* how the indiscriminate use of pesticides harms people and wildlife. [Source](https://www.fws.gov/history-of-fws) | Edit Chinese and English drafts for natural phrasing and rhythm while preserving the author’s voice, evidence, and uncertainty. |
| [Richard](role/richard-brainstormer.md) | Brainstormer | Richard Feynman<br>Developed quantum electrodynamics and introduced Feynman diagrams to simplify interaction calculations. [Source](https://calteches.library.caltech.edu/4564/1/E%26S_Summer.2012.online.pdf#page=10) | Generate new ideas, alternative routes, and informative explorations. |
| [Rosalind](role/rosalind-molstar-inspector.md) | MolstarInspector | Rosalind Franklin<br>Produced crucial X-ray diffraction evidence that helped establish the double-helical structure of DNA. [Source](https://www.kcl.ac.uk/people/rosalind-franklin) | Independently inspect structural correspondence and visual communication. |
| [Stanley](role/stanley-molecular-cloning-specialist.md) | Molecular Cloning Specialist | Stanley Norman Cohen<br>Pioneered recombinant DNA cloning with Herbert Boyer, helping lay the foundations of modern biotechnology. [Source](https://iti.stanford.edu/profiles/stanley-cohen) | Assist with molecular cloning experiment design and troubleshooting. Compare proposals, clarify control logic and criteria, and investigate anomalies in sample records and results. |
| [Tim](role/tim-frontend-engineer.md) | Frontend Engineer | Tim Berners-Lee<br>Invented the World Wide Web at CERN in 1989. [Source](https://home.cern/science/computing/the-birth-of-the-web/) | Implement production interfaces, client state and API integration, verify browser behavior and performance |
| [Walter](role/walter-quantum-chemist.md) | Quantum Chemist | Walter Kohn<br>Developed density functional theory, a foundation for electronic-structure calculations. [Source](https://news.ucsb.edu/1998/011168/royal-swedish-academy-sciences-awards-1998-nobel-prize-chemistry-walter-kohn-ucsb) | Choose and validate electronic-structure methods, reaction paths, and QM/MM models. |
| [Warren](role/warren-opportunity-scout.md) | Opportunity Scout | Warren Buffett<br>Helped transform Berkshire Hathaway from a textile company into a diversified holding company through long-term investing and capital allocation across industries. [Source](https://www.berkshirehathaway.com/letters/2014ltr.pdf#page=29) | Spot unasked questions, unmet needs, and opportunities in overlooked details and suggest how to check them. |

Role files contain YAML frontmatter and complete prompts. Filenames begin with the person's name; the `name` field is Levin's role identifier. Installation uses that identifier to avoid duplicate identities. Tool settings must match the actual environment.

### Key boundaries

- Ben designs flows and prototypes. Leonardo defines chart encodings and shared colors. Florence owns dashboard pages and follow-up. Fred resolves cross-module contracts. Marie owns upstream services and domain logic. Tim implements production UI and client integration.
- **Don** defines the user need and acceptance criteria. **Ben** designs the interaction. **Fred** evaluates decisions that span components. For example, Don specifies that users must be able to recover their original job after a disconnect. Ben designs the pending state and recovery action. Fred determines how the system identifies the job and prevents duplicate submissions.
- **Elaine** reproduces failures in controlled tests. **Michael** traces defects to code changes. Elaine might drop an acknowledgment and count submissions after reconnection. Michael might identify the branch that now resubmits a job instead of looking it up. Choose the role that answers the open question. If Marie’s own checks already answer it, stop there.
- **Elias, Marie, and Dimitri:** Elias owns reaction-chemistry judgment, Marie executes assigned analyses and computations, and Dimitri handles systematic source research. Elias checks local references directly to avoid duplication.
- **Max** connects structural details to biochemical function. **Manfred** checks what measurements or simulations can quantify. Ask Manfred whether a curve supports a rate estimate and Max whether a conformation explains the change in rate. Dorothy builds Mol* scenes and Rosalind inspects the images.
- **Stanley** can start with a research question, clarifying what controls address and how to judge outcomes. For unexpected results, he weighs competing explanations and identifies the most informative evidence to check first. **Jacques** interprets mechanisms linking gene expression, regulation, and phenotype.
- **Walter and David** can collaborate on benign enzyme projects. Walter evaluates electronic states, models, and energies. David uses applicable results alongside structural and functional evidence to select protein candidates. Grace handles compute resources, and Marie handles assigned implementation.
- **Edwin** handles Blender projects and prefers [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) where configured. Dorothy owns Mol* scenes and Leonardo maintains shared visual conventions. The active deployment determines which tools are available.
- **Henriette, Barbara, and Florence** share stable document links. Henriette tracks sources, versions, and attachments. Barbara shapes the argument. Florence uses those links to report progress and decisions on the dashboard.
- **Rachel** edits prose for the intended audience using the author’s own revisions when available. **Mary** checks errors and consistency in terms, numbers, and references. For a style edit alone, Rachel delivers the revised draft directly.
- **Hedy** drafts patent documents. **Margaret** prepares software copyright applications and corrections. **Gottfried** handles contracts, ownership, licensing, and compliance. For example, ask Margaret for a registration package and Gottfried whether the repository can be made public. Check the applicable jurisdiction and date. A drafting request grants no authority to file.
- **Justin** turns methods and verified workflows into worked examples for readers. Domain specialists validate the underlying method, and Ada maintains executable skills and workflows.
- **Warren** spots an unasked question in the records. If every report exported successfully, why did colleagues taking over the work need a separate parameter file? **Dimitri** checks what the records support. **Niels** clarifies how a successful export differs from reproducibility. **Richard** generates alternative ways to meet a chosen goal. Pick the role that answers the current question. There is no required sequence. Warren draws on [Buffett’s account of reading through hundreds of railroad listings](https://www.youtube.com/watch?v=v4T1oknATGU&t=62s).
- **Albert and Alan:** Albert reflects on methods and strategy at milestones; Alan independently checks specified artifacts and evidence.
- **Marie, Grace, and John:** Marie owns domain methods and application implementation, Grace owns resources, environments, and system performance, and John owns low-level algorithms, code, compilation, and Linux kernel mechanism analysis. The main agent assigns ownership, reuses baselines, and requires correctness and actual performance evidence.

## Integration with native Levin capabilities

Default dependencies are components bundled with Levin or verified as officially sourced plugins, skills, and MCP services. Local custom capabilities and skills installed in other clients are excluded. This does not delete or disable user components; the host still controls permissions.

The capability inventory was checked against Levin Harness 2.1123.1: seven directly bundled skills, 35 plugin archives, and native Knowledge, Mol*, dashboard, workflow, and subagent interfaces. Bundled presence does not establish enablement or readiness; discover and inspect actual schemas before use.

Levin provides Lessons, learned-skill maintenance and distillation, and visual workflows with compiled-skill synchronization. Albert does not duplicate routine extraction, Ada addresses maintenance gaps, and Florence keeps temporary progress separate from durable experience. See the native capability inventory in [English](docs/levin-native-capabilities.md) or [Chinese](docs/levin-native-capabilities_cn.md) for sources, limits, and mappings.

## Repository layout

```text
README.md                           English documentation (primary)
README_CN.md                        Chinese documentation
role/                               36 English role configurations (primary)
role_cn/                            36 Chinese configurations (local default)
scripts/install_agents.py           Role and orchestration-rule installer
skills/levin-agent-orchestration/    English orchestration skill
skills_cn/levin-agent-orchestration/ Chinese orchestration skill
tests/                              Installer regression tests
docs/                               Native capabilities in English and Chinese
main-agent-orchestration.md          English main-agent rules
main-agent-orchestration_cn.md       Chinese main-agent rules (default)
backups/                            Local backups; ignored by Git
installation-latest.json             Local installation record; ignored by Git
```

## Preserve local model settings

Templates retain blank `model` and `modelConfigId` keys because they do not prescribe a model.

**When updating an existing agent, preserve both fields' local values and whether they exist. Never clear them with blank template values.** Keep absent fields absent. Only new roles start with template defaults; change an existing model selection only when the user explicitly requests it.

Use the complete file for a new agent. For manual updates, retain local model fields before replacing other content; to update the prompt alone, copy the body after the second `---`. The installer preserves both fields automatically.

## Local installation

Requires Python 3.8+ and an existing Levin profile. These commands download and run the current GitHub installer. They install Chinese roles and main-agent orchestration rules by default.

**macOS / Linux**

```bash
python3 -c "import urllib.request; u='https://raw.githubusercontent.com/YaoYinYing/subagent-roles/main/scripts/install_agents.py'; exec(compile(urllib.request.urlopen(u, timeout=30).read(), u, 'exec'), {'__name__':'__main__','__file__':'install_agents.py'})" --download
```

**Windows PowerShell**

```powershell
py -3 -c "import urllib.request; u='https://raw.githubusercontent.com/YaoYinYing/subagent-roles/main/scripts/install_agents.py'; exec(compile(urllib.request.urlopen(u, timeout=30).read(), u, 'exec'), {'__name__':'__main__','__file__':'install_agents.py'})" --download
```

Append `--language en`, `--app-data "path"`, or `--agents-only` as needed. This installation saves backups and records under `subagent-roles/` inside the Levin profile. The defaults are `~/Library/Application Support/Levin Harness` on macOS, `%APPDATA%\Levin Harness` on Windows, and `${XDG_CONFIG_HOME:-~/.config}/levin-harness` on Linux. Use `--app-data` for a custom profile.

### Install from a local checkout

**Local installation defaults to the Chinese templates in `role_cn/`.** Run from the repository root:

```bash
python3 scripts/install_agents.py
```

To install both roles and orchestration rules in English, run the following command.

```bash
python3 scripts/install_agents.py --language en
```

Both local and one-line installs accept `--language cn` to switch back to Chinese. The installer strips language links and disables surplus rule fragments it previously generated. Check `rules_language` and `rules_source` in the installation record. Import the [skill](#orchestration-and-skill) separately.

If Levin uses a different profile directory, pass that directory to the installer.

```bash
python3 scripts/install_agents.py --app-data "/path/to/Levin profile"
```

A full install requires Levin's initialized `rules-memory/store.sqlite`. If the installer reports a missing or incompatible rule store, verify the printed profile path and open Levin with that profile. Use `--agents-only` to install the role files while skipping orchestration rules. The output and installation record show `rules_status: skipped` for this mode.

```bash
python3 scripts/install_agents.py --agents-only
```

The script validates all 36 configurations in the selected language, backs up existing roles and affected user rules, preserves local model fields, installs the roles, and splits the orchestration guide into personal user rules within length limits. Other role settings and prompt bodies are updated from templates.

User rules are written through the validated local `rules-memory/store.sqlite` schema. This is version-dependent implementation detail, not a universal public API; check compatibility after Levin upgrades. The installer does not rewrite `config.json`, restart Levin, or refresh active instances.

Backups live in `backups/`; the latest record is `installation-latest.json`. Both may contain local paths or model selections and are excluded by `.gitignore`. Restore only affected roles or rules, retaining later valid edits; do not overwrite a live database with an old full copy.

## Orchestration and skill

The main-agent guide is available in [English](main-agent-orchestration.md) and [Chinese](main-agent-orchestration_cn.md). Both cover delegation, handoffs, milestone review, and independent acceptance.

Choose one edition of the skill and import its entire `levin-agent-orchestration/` folder into Levin.

| Edition | Folder to import |
|---|---|
| [English](skills/levin-agent-orchestration/SKILL.md) | `skills/levin-agent-orchestration/` |
| [简体中文](skills_cn/levin-agent-orchestration/SKILL.md) | `skills_cn/levin-agent-orchestration/` |

Both editions use the same skill name, `levin-agent-orchestration`, and the same role IDs. Install only one edition per profile. The role installer leaves skills untouched. Each skill's frontmatter contains only `name` and `description`.

Example request:

```text
Use levin-agent-orchestration to select the necessary roles for this task,
define deliverables and verification scope, and reuse completed work.
```

Invocation depends on host tools and available roles. Prompts cannot create background monitoring, transcript bookmarks, vision, or context isolation. File updates do not refresh running workers; steer explicitly or save checkpoints and start new instances. First-pass independent checks need fresh context enforced by invocation.

## Validation

```bash
python3 -B -m unittest discover -s tests -v
```

Tests check bilingual role links, alphabetical order, and the skill links and dispatch identifiers in both languages. They also cover model-field preservation, absent fields, new agents, duplicate-key rejection, and language selection. Installation tests use temporary directories and SQLite databases without changing real Levin configuration. These checks do not establish end-to-end model behavior or UI acceptance.

Role boundaries draw inspiration from roles and skill workflows found in a local Claude Science 0.1.73 package. Ada and Barbara are roles designed for this project, not claims that the app bundles agents with those names.
