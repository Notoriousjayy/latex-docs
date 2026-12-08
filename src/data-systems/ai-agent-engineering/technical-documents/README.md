# AI Agent Engineering — Technical Documents

## Overview

Standalone technical references that complement the [AI Agent Engineering curriculum](../README.md). These documents describe proposed designs and implementation techniques, not deployed or independently certified agent systems.

## Documents

- [Vendor-Neutral Agent Runtime Integration and Qualification](agent-runtime-integration-and-qualification.tex) — repository-specific proposed runtime adapter, isolation, capability negotiation, selection and qualification specification with [reference artifacts](agent-runtime-integration-and-qualification-reference/README.md). No native configuration is qualified; CI and publication require verification.

- [Open-Source AI Coding Assistants and Autonomous Software Engineering Agents: Technical Evaluation](open-source-ai-coding-agents-technical-evaluation.tex) — 21-page, seven-platform evaluation covering reference architecture, licensing, model compatibility, execution isolation, threat modeling, controlled benchmarks, GitHub governance, and phased deployment. The architecture and scoring are proposals, not verified comparative benchmark outcomes.

- [Engineering Software with AI Coding Agents](engineering-software-with-ai-coding-agents/README.md) — 30-chapter technical reference with editable TikZ diagrams, workflow patterns, implementation labs, reference skills and Python examples. Local standalone fallback build passed; repository CI and live agent qualification remain outstanding.

- [Custom Harness Engineering for AI Coding Agents: Architecture, Design Patterns, Context Management, Verification Loops, and Enterprise Implementation with Claude Code and Codex](custom-harness-engineering-guide.tex) — 35 core sections, native TikZ diagrams, 30 patterns, 18 labs, source verification register and companion implementation. See the [capability register](custom-harness-engineering-capability-register.csv) and [reference examples](custom-harness-engineering-reference/README.md). Local standalone build and tests passed; native-agent and repository CI qualification remain outstanding.

- [AI Agent Workflow and Orchestration Patterns](ai-agent-workflow-orchestration-patterns-guide.tex) — modular pdfLaTeX technical reference with twelve native TikZ architecture diagrams, qualitative design trade-offs, MCP/A2A boundaries, governed AppSec example, bounded Python control loop, and measurable verification criteria.

- [Agent Skills Engineering: Specification, Architecture, Testing, and Security](agent-skills-engineering-guide.tex) — comprehensive guide to the Agent Skills specification, package architecture, authoring, installation, cross-agent compatibility, Python skill implementation, testing, security, and governance.

- [Multi-Language AI Agent Skills: Verified Repositories, Installation and Governance](agent-skills-multilanguage-guide.tex) — source-checked skill packs and directories, current CLI installation commandbook, C/C++, Java, Python, Go, Rust, TypeScript, framework references, and security/governance review checklists.
- [Agent Engineering Standards: SKILL.md, AGENTS.md, MCP, and Agent Harnesses](agent-engineering-standards-skills-agents-mcp-harnesses.tex) — comprehensive, repository-compatible technical reference covering instruction boundaries, reusable skills, MCP protocol architecture, harness control loops, security, implementation examples, validation and an adoption roadmap.
- [AI Agent Harness Architecture and Engineering Guide](ai-agent-harness-architecture-and-engineering-guide.tex) — an editable, self-contained LaTeX reference with an architecture diagram, eight harness components, a bounded Python control-loop example, context and memory management, security guardrails, verification evidence, an eight-phase roadmap, and a practical repository-aware coding-agent laboratory.
- [AGENTS.md: Repository-Aware Guidance for AI Coding Agents](agents-md-repository-guidance.tex) — a pdfLaTeX-compatible engineering reference covering instruction-file conventions, scope and overrides, agent security controls, and a repository-specific implementation plan with a reusable AGENTS.md template.

- [OpenAI Codex Custom Subagents: Configuration, Precedence, and Secure Orchestration](codex-custom-subagents-technical-guide.tex) — repository-compatible technical reference with role configuration, model resolution, security boundaries, orchestration diagrams, TOML examples, and validation checklist.
- [OpenAI Codex Integration with GitHub Copilot](codex-github-copilot-integration-guide.tex) — 22-page engineering guide covering GitHub and VS Code setup, cloud issue handoff, local harness execution, identity and permission boundaries, agent instructions, CI/CD examples, enterprise governance and troubleshooting.

- [Agent Harness Course Study (six standalone documents)](agent-harness-course-study/README.md) — source-specific architecture analysis, operating guide, security assessment, vendor-neutral Python design, curriculum crosswalk, and laboratory workbook.

## Build and validation

From the repository root:

```bash
make preflight
make build-category-data-systems
```

To compile the open-source coding agent evaluation independently:

```bash
cd src/data-systems/ai-agent-engineering/technical-documents
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error open-source-ai-coding-agents-technical-evaluation.tex
```

To compile the document independently:

```bash
cd src/data-systems/ai-agent-engineering/technical-documents
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error ai-agent-harness-architecture-and-engineering-guide.tex
```

The source uses an editable, native TikZ architecture diagram and requires no external image assets. LaTeX outputs are generated by the repository build and deployment workflows rather than committed alongside the source.

## Related material

- [16-week AI Agent Engineering syllabus](../curriculum/ai-agent-engineering-comprehensive-syllabus.tex)
- [Agent harness laboratory presentation](../curriculum/lab-presentations/l05-agent-harness.tex)
- [Data Systems](../../README.md)

## Game asset engineering harness companion

- [AI-Assisted Game Asset Engineering with Vendor-Neutral Agent Harnesses](game-asset-engineering/README.md) — proposed secure multimodal extension, typed contracts, artifact governance, verification, and phased implementation.
