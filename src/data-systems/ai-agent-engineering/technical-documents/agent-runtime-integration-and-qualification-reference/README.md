# Vendor-neutral runtime integration reference artifacts

Companion to [the technical specification](../agent-runtime-integration-and-qualification.tex) and [the source evaluation](../open-source-ai-coding-agents-technical-evaluation.tex). All records are proposed or documented, not evidence of production qualification. The 26 embedded diagrams are editable native TikZ sketches; no external PlantUML sources or JPEG files are required by this increment.

- [Baseline](baseline.md), [source evidence](sources.csv), [runtime capabilities](runtime-capabilities.csv), [requirements](requirements.csv), [threats and controls](threat-controls.csv), [ADRs](adrs.csv), [roadmap](backlog.csv), [seed tasks](benchmark-tasks.csv).
- [Reference code](runtime_reference.py) and [tests](test_runtime_reference.py): offline pure selection and fixture verification only. Run `python -m unittest -v` in this directory. Config digests and evidence labels in fixtures are synthetic; no signature or real runner is implemented.
- Schemas are proposed v1 minimum examples. Runtime and qualification records must be bound to independently trusted digests and signer in a production implementation. No live data or credentials.
- Qualification scorecard Template and Blank are printable Markdown variants. Readiness checklist is proposal-only.

Validation status: source inspection and official rolling documentation checks performed; exact vendor release contracts, production qualification, local repository build and Pages publication not established. The seed corpus is not the full B0–B4 corpus. The architecture diagrams are sketches rather than formal UML/C4 models. The reference code is not integrated into the operational harness.
