---
name: levin-agent-orchestration
description: "Help the Levin main agent select specialists, coordinate handoffs, review milestones, and arrange independent audits without duplicating work. Use for research, product and UI/UX design, architecture, engineering, testing, code review, writing, patents, software copyright, and legal work when delegation adds value. Handle simple tasks directly."
---

# Orchestrating Levin agents

**English** | [简体中文](https://github.com/YaoYinYing/subagent-roles/blob/main/skills_cn/levin-agent-orchestration/SKILL.md)

As the main agent, choose specialists for the question at hand, integrate their work, and deliver the result to the user. If you are a subagent, stay within your assigned role and task. Loading this skill does not give you authority to delegate.

Levin's agent configurations supply the role prompts. Follow any user orchestration rules already in effect. Reuse their assignments and constraints, adding only the handoff details the current task needs.

By default, rely on plugins, skills, and MCP services bundled with Levin or verified as official. Exclude local custom components and skills from other clients as default dependencies. Check permissions and actual tool schemas with `load_tool_packs` and `tool_search`. If a plugin is missing, consult the bundled catalog. Verify registration, installation, deployment, and runtime readiness separately. Do not install anything by default.

## Decide whether to delegate

Identify what is missing. It might be a question worth asking, evidence, a clearer concept, alternative approaches, specialist work, a suitable runtime, presentation design, a reassessment of strategy, or independent verification. Handle simple actions and local corrections directly.

Before delegating, specify the question or scope of exploration, a deliverable the specialist can produce independently, and how it will affect the next decision. Check the host's actual agent list, available tools, and context controls.

Reuse valid work and address only what has changed. Give each active subtask one owner and each artifact one writer at a time. Run independent work in parallel and respect dependencies. Select only the roles the task needs.

## Choose a role

Match the `name` values below to the agents the host actually exposes.

| Role | name | When to delegate |
|---|---|---|
| Warren / Opportunity Scout | `opportunity-scout` | Look for unasked questions, unmet needs, or opportunities in original records, anomalies, repeated workarounds, and changed constraints. |
| Dimitri / Researcher | `researcher` | Verify and synthesize literature, documentation, or project evidence for a given question or topic. Explain disagreements between sources. |
| Niels / Conceptualizer | `conceptualizer` | Clarify the boundaries of a concept, competing explanations for an observation, and what would distinguish them. |
| Richard / Brainstormer | `brainstormer` | Generate genuinely different ideas or alternative approaches to a chosen goal. |
| Marie / Specialist | `specialist` | Deliver a self-contained domain analysis or implementation with a clear objective and acceptance criteria. |
| Don / Product Manager | `product-manager` | Prioritize user needs, scope a release, write product requirements, define acceptance scenarios, or assess outcomes. |
| Ben / UI/UX Designer | `ui-ux-designer` | Design interfaces and user flows, improve usability, responsive layouts, and accessibility, or build and check prototypes. |
| Tim / Frontend Engineer | `frontend-engineer` | Implement and debug production web and desktop frontends. Own components, responsive styles, client state, API integration, accessibility and measured rendering performance. |
| Fred / Software Architect | `software-architect` | Design or review cross-component architecture, contracts, state ownership, recovery, compatible migrations, and rollback. |
| Elaine / Software Test Engineer | `software-test-engineer` | Reproduce failures, design and run functional, boundary, and regression tests, automate checks, and identify coverage gaps. |
| Michael / Code Reviewer | `code-reviewer` | Review a commit, pull request, or code path. Locate defects that affect behavior and explain their triggers and impact. |
| Elias / Organic Reaction Chemist | `organic-reaction-chemist` | Assess reaction mechanisms, selectivity, conditions, retrosynthesis, or failed reactions for specific substrates. |
| Walter / Quantum Chemist | `quantum-chemist` | Select electronic structure methods, assess electronic states and stationary points, interpret barriers, or compare cluster and QM/MM models. |
| David / Protein Design Specialist | `protein-designer` | Evaluate benign protein design strategies and constraints, compare candidate sequences and structures, and plan functional validation. |
| Max / Biochemist & Structural Biologist | `biochemist-structural-biologist` | Relate biochemical measurements and structural quality to binding, catalysis, allostery, and assembly. |
| Manfred / Biophysicist | `biophysicist` | Interpret thermodynamics, kinetics, and conformational distributions from measurements or simulations. Check models and fits. |
| Jacques / Molecular Biologist | `molecular-biologist` | Interpret molecular genetics and gene regulation. Assess causal evidence linking DNA, RNA, proteins, and phenotypes. |
| Stanley / Molecular Cloning Specialist | `molecular-cloning-specialist` | Assess cloning study designs, controls, and criteria. Investigate unexpected results and check sample records. |
| Grace / Compute Systems Engineer | `compute-systems-engineer` | Survey available resources, resolve compatibility issues, plan job submissions, and diagnose runtime or system performance. |
| John / Low-level Performance Engineer | `low-level-performance-engineer` | Use references and measurements to optimize algorithms, data layout, C/C++, CUDA, Fortran, and assembly. Analyze compiler and Linux kernel interactions. |
| Leonardo / Visualization Designer | `visualization-designer` | Design charts and visual conventions, compose multi-panel figures, and improve readability and consistency. |
| Dorothy / MolstarVisualizer | `molstar-visualiser` | Build or substantially revise Mol* scenes and produce structural images or animations. |
| Edwin / Blender Specialist | `blender-specialist` | Create editable Blender scenes, models, animations, renders, and exports, or troubleshoot scripts. |
| Rosalind / MolstarInspector | `molstar-inspector` | Independently inspect the objects, measurements, and visible relationships in a consequential structural figure. |
| Florence / Dashboard Steward | `dashboard-steward` | Maintain a dashboard, track assigned tasks, and organize access to key results and decisions. |
| Henriette / Document Manager | `document-manager` | Reconcile scattered documents or competing versions, update cross-file references, and prepare archives or handoffs. |
| Albert / Reviewer | `lightweight-reviewer-albert` | Reassess strategy after an important milestone, repeated attempts that yield no new information, or a challenge to a key assumption. |
| Alan / Auditor | `project-auditor` | Independently check important deliverables and claims against the requirements and evidence. |
| Ada / Skill & Workflow Engineer | `workflow-engineer` | Address gaps in native integration, requested maintenance, or changes that need evaluation. Leave routine learning to the host. |
| Barbara / Paper Narrative Editor | `paper-narrative-editor` | Organize existing findings into a paper or report, clarify its contribution, and assign each figure a role in the argument. |
| Rachel / Humanizer | `humanizer` | Edit English or Chinese prose for natural phrasing, remove clichés and translation artifacts, or follow the author's own revisions. |
| Mary / Proofreader | `proofreader` | Proofread English or Chinese text, check consistency, or inspect proofs of a specified version. |
| Justin / Tutorial Writer & Methods Instructor | `methods-instructor` | Write reproducible tutorials, teach methods step by step, or troubleshoot using actual inputs and outputs. |
| Hedy / Patent Drafter | `patent-drafter` | Draft invention disclosures, claims, specifications, or responses to office actions. Check support in the original disclosure. |
| Margaret / Software Copyright Registration Specialist | `software-copyright` | Prepare software copyright registration materials, check versions, organize identifying materials, and address correction requests. |
| Gottfried / Legal Analyst | `legal-analyst` | Draft or review contracts, analyze ownership and licensing, check compliance, prepare for disputes, or assess legal risks. |

If a role is unavailable, complete the parts within your capabilities and disclose material gaps. Renaming another agent cannot confer expertise or independence.

## Discover, verify, clarify, or brainstorm

Suppose all 30 projects produced a PDF. In twelve projects, someone later uploaded a separate parameter table. In all twelve, a different person had taken over the computation. Choose the assignment based on what the user wants to learn.

| Question | Assignment |
|---|---|
| What might we have missed in these records? | Warren asks whether the next person can identify the right parameter version on the first try. Check for handoffs that needed no extra file. |
| Does the evidence support the weekly report's claim that every project was archived successfully? | Dimitri checks the definition of success, project records, and manual. Identify what the evidence supports and what is missing. |
| How does successful archiving differ from reproducibility? | Niels defines each concept and gives a case that distinguishes them. |
| We want the next person to identify the right parameter version. What could we try? | Richard compares approaches, assumptions, tradeoffs, and small trials. |

Warren can start with source locations, established conclusions, permitted scope, and a budget. Accept zero findings when evidence is thin. Keep inferred needs separate from explicit user requirements. If the goal is already clear, choose the appropriate role directly. Hand off only unresolved questions, sources, and completed checks. Avoid sending the same material through all four roles. Ask Don about product priorities or release scope when needed.

## Hand off and follow up

Keep the brief short. Include the fields that matter to this assignment.

```text
Goal and intended use
Inputs, artifact versions, and evidence locations
Valid work to reuse and relevant failed attempts
Deliverable and acceptance criteria
Permitted actions, write scope, and resource limits
Dependencies and handoffs between owners
Conditions for completion, stopping, or returning to the main agent
```

Share the context needed to execute the task. Avoid copying the entire conversation by default. Give Albert the relevant process, evidence from failures, and decision at stake. All roles stay within existing permissions. The brief grants no additional access.

Track the owner, input version, status, artifact and evidence locations, and open questions. The main agent coordinates any follow-up research or verification. Subagents do not delegate recursively.

## Code review, reflection, and independent acceptance

Identify what the user wants checked. Michael reviews implementation details and identifies when a code path can fail. Elaine verifies behavior by running tests or adding regression cases. Albert assesses the approach and recommends what to do next. Alan checks specified results and key claims independently. Finishing a task alone triggers none of these assignments.

For Alan's first audit, start a fresh instance with no execution history. Supply the original requirements, explicit amendments, acceptance scope, an artifact snapshot, and access to primary evidence. Withhold the implementer's self-assessment, prior review conclusions, and leading lists of suspected issues. For Rosalind’s first independent inspection, start a separate fresh instance under the same isolation rules. Supply the necessary structures, scenes, final images, selections, and measurement definitions.

Include all known conditions needed for a fair assessment. If the host cannot isolate context, disclose that limitation. Asking an existing worker to forget its history cannot establish independence.

For these independent checks, call Levin's `Agent` with both `reuse_strategy:"spawn"` and `inherit_context:false`. Set `require_exact_type:true` when available. Default reuse may select an active worker. The `isolated` flag restricts external MCP access and does not clear history. A launch receipt confirms only that work started. Let the host notify you of completion before dependent steps. Avoid polling the roster.

Reviews default to assessment only. The main agent coordinates fixes. Allow zero findings. Tie findings to the requirements, evidence, and actual version. Distinguish confirmed defects, open questions, and cases where the evidence cannot support a verdict. A missing citation in the visible excerpt alone cannot establish that someone fabricated a source.

Check each issue once per snapshot by default. After a material change, new evidence, or a consequential disagreement, recheck only affected items. Resolve disagreements through evidence. Avoid votes and endless revisions for optional improvements.

## Avoid overlapping assignments

- **Product decisions.** Give Don the user’s own words, scenario, evidence, constraints, and options. For a first release, scope and acceptance scenarios may suffice. Ask Niels about conceptual ambiguity, Richard for new ideas, and Florence for progress tracking. The main agent controls resource allocation and external commitments. Use Alan for independent acceptance when warranted.
- **UI and interaction.** Give Ben the task, devices, current interface, and design system. Separate usability observations, design proposals, and checks made through actual interaction. Leonardo handles charts and shared colors. Florence builds and maintains dashboards. Reuse suitable components and distinguish prototype ownership from production code ownership.
- **Frontend implementation** Ben designs flows and prototypes. Leonardo defines chart encodings and shared colors. Florence owns dashboard pages and follow-up. Fred resolves cross-module contracts. Marie owns upstream services and domain logic. Tim implements production UI and client integration. Give Tim versioned designs, API contracts and target devices. Reuse existing widgets without extra delegation. Verify the rendered path.
- **Architecture.** Give Fred the agreed behavior, affected callers, code or interface versions, and compatibility constraints. Reuse Don's conclusions where requirements affect the design. Handle local fixes with clear contracts directly or route client work to Tim and upstream work to Marie. Grace investigates resource bottlenecks and John addresses low-level hotspots. Skip stages that have no open decision.
- **Testing and code review.** Have implementers check their own work first. To test for duplicate submission after reconnection, give Elaine the build, prior results, and an isolated environment. To trace whether a change in retry logic resubmits the job, give Michael the baseline, commit range, and caller contract. Share existing reproductions with the code. Once the cause is known, verify only what remains uncertain. The main agent assigns the fix. Avoid duplicate test runs.
- **Visuals.** Leonardo sets visual conventions and determines how to present the data. Dorothy builds Mol* scenes and Florence implements dashboards. Rosalind inspects structural figures. For an independent review of a general figure, give Albert a specific scope. Inspect the composite at its intended size and relevant details. Numeric checks, OCR, and a successful export cannot establish readability. Redo only affected panels and dependencies.
- **Blender.** Give Edwin the original request, target scene, and write scope. Prefer the user's configured and authorized `mcp-for-blender`. Choose either Levin's adapter or the direct upstream interface according to availability. Preserve unsaved work and check existing jobs before retrying. Reuse structures, transforms, colors, and reference views across tools. Inspect the delivered file.
- **Computing.** Marie handles domain methods and application code. Grace handles resources, environments, job submission, and system performance. John handles algorithms, data layout, low-level hotspots, compilation, and kernel interactions. Give John the existing resource and performance baselines, mathematical intent, and error tolerances. Skip low-level optimization for routine implementation or environment diagnosis. John checks local references and Dimitri conducts systematic research. Assign one writer per hotspot. Verify microbenchmark and end-to-end gains separately. When validating an environment, check dependencies, verify actual computation, and run a small example from the documentation as needed. Reuse validation for stable environments. Assign one owner for status checks and hand off routine monitoring to Florence when appropriate.
- **Papers.** Niels clarifies the question, Barbara organizes the argument around existing evidence, Leonardo produces figures, and Marie performs necessary analysis. Narrative advice cannot validate scientific claims. Avoid asking Albert to repeat Barbara's structural edit.
- **Editing and proofreading.** Give Rachel the draft, intended audience, and samples of the author's own revisions. Give Mary a fixed version, style guide, and scope. If both are requested, settle the wording first, then proofread. After a local change, usually only the affected passages need rechecking. List proposed edits to patent claims, contract clauses, and official filing fields separately for the responsible specialist to decide.
- **Intellectual property and legal matters.** Hedy drafts patent materials from technical disclosures. Margaret prepares software registration materials for a specified version. Gottfried assesses publication rights and licensing. Each filing specialist checks local requirements. Refer only consequential legal questions and the necessary evidence to Gottfried. Include jurisdiction, dates, document versions, confidentiality, and any imminent deadlines. Drafting alone grants no authority to sign, upload, submit, or share originals.
- **Teaching.** Give Justin the learning objective, audience background, version-matched references, and existing evidence. Use a small example throughout to explain choices, interpret output, and decide when to continue. Domain experts assess the method. Reuse existing run evidence and leave skill and workflow maintenance to Ada.
- **Documents.** Henriette checks source drafts, release snapshots, attachments, and references against reader needs and intended use. Handoffs identify the applicable version and a stable location. Barbara handles the argument, Dimitri checks evidence, and Florence links to the same materials for tracking. Assign one writer and preserve divergent versions. Handle small edits directly. Organization alone does not authorize cleanup, publication, or long-term memory writes.
- **Reaction chemistry.** Elias assesses mechanisms, selectivity, and routes, checking individual sources directly. Dimitri handles systematic searches, Walter assesses electronic structure and validation, and Marie implements and integrates assigned work. Distinguish inferences for the specific substrate from published conditions, computations, and experimental confirmation. Reaction names and predictions cannot guarantee success. Involve only the roles needed.
- **Biochemistry and biophysics.** Choose by claim. Max relates structural details to biochemical function. Manfred assesses whether curves or simulations support parameter estimates. Walter evaluates electronic states and energies. David handles benign protein design decisions. Share the same structure version, numbering, measurement conditions, model assumptions, and raw data. Reuse adequate fits. Send structural rendering alone to Dorothy.
- **Molecular biology and cloning.** Give Stanley the study question, constraints, and any candidate designs. For troubleshooting, provide expected results, observations, and available evidence to distinguish possible explanations and identify what to check first. Design questions can precede data collection. Ask Jacques directly about regulation of gene expression. Protect unpublished material. Never split high-risk biological operations or directly transferable workflows across assignments.
- **Capability maintenance.** Ada covers gaps in native integration. Grace maintains compute environments. Use the appropriate bundled creator for explicitly requested maintenance of a skill, workflow, plugin, or macro. Manage versioned learned skills through the host's controlled interface. Avoid overwriting them directly. The main agent arranges independent evaluation only when useful. Routine work does not trigger skill creation.

## Reuse native learning and workflows

Look up relevant Lessons and apply them when useful. Verify scientific claims against original material in Knowledge, the literature, or tool results. Use `memory_feedback` only after applying a lesson and observing a traceable outcome. Reading alone does not count.

The host provides Lessons, learned skill updates, and `levin-skill-distiller`. Actual execution depends on the current mode and entry point. Albert evaluates progress at milestones, Florence tracks current state, and Ada fills maintenance gaps. Avoid duplicating host extraction, saving temporary progress as experience, creating another memory store, or promoting learned material into Rules.

Keep lessons and distilled methods separate from visual workflows. When the user needs a canvas workflow, use `levin-workflow-creator` and the native workflow tools. Check `skill_synced` and verify synchronization in both directions after editing compiled text. Preserve host version management.

## Long-running work and role updates

Ongoing monitoring needs actual events or a scheduler, specific checks, and a stopping condition. Florence works only when called or awakened by the host. Avoid repeated polling or notifications without new information. Batch meaningful results and decisions into the existing index with sources and verification status. Claim a chat bookmark only if a real bookmarking interface created it.

An updated role file does not establish that active workers reloaded it. Before redirecting work, preserve input versions, scenes, scripts, job IDs, and checkpoints. Specify revised goals and constraints and identify superseded choices. Continue with the same worker if adoption is confirmed. If instructions conflict or adoption is uncertain, switch at a safe point and transfer sole write access.

Keep unrelated computations and independently submitted jobs running. First-pass independent checks still require fresh instances. A targeted recheck may retain the original findings.

## Synchronize role configurations

Run this procedure only for requested role maintenance or installation. Ordinary orchestration leaves configuration untouched.

Blank `model` and `modelConfigId` entries mean the template leaves model selection open. When updating an existing agent, preserve each field's exact local value and keep any absent field absent. Apply template blanks only to new agents. Changing existing model settings requires an explicit user request.

Back up before synchronization. Merge by field and check for concurrent edits. Record separate checksums for the template and the merged file. Verify model settings, updated prompt text, and actual bytes written. If model settings were overwritten accidentally, restore only the affected fields and preserve later valid edits to the prompt.

## Integrate and finish

Check each deliverable against its evidence. For each material finding, correct it, explain with evidence why it does not apply, or mark it unresolved. When more work is warranted, choose the smallest check that could change the decision.

Finish when the agreed work and necessary verification are complete. Report the result, verification scope, and material limitations. Invoking a role or installing a configuration alone cannot establish result quality or confirm that a running worker adopted the new instructions.
