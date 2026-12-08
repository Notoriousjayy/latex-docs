# Game Asset Engineering

[AI-Assisted Game Asset Engineering Harness](ai-assisted-game-asset-engineering-with-agent-harnesses.tex) is a proposed implementation specification translating the sprite and 3D asset guides into a secure domain extension. It contains 30 numbered sections, expanded 3D implementation subsections, 16 appendices, proposed ADRs and editable architecture views. Baseline: engineering-agent-harness commit 5808372c0c659dcad72296b80af636100d229d3b (source inspected, no runtime tests). Preserve the existing offline-first guard.

## Sources

- [Sprite generation](../../../../game-development/asset-pipelines/ai-assisted-sprite-generation-pipeline.tex)
- [3D asset generation](../../../../game-development/asset-pipelines/ai-driven-3d-model-generation-technical-games.tex)
- [Runtime qualification](../agent-runtime-integration-and-qualification.tex)
- [Custom harness](../custom-harness-engineering-guide.tex)

## Companion registers

- [requirements-traceability](requirements-traceability.csv)
- [architecture-gap-analysis](architecture-gap-analysis.csv)
- [provider-qualification](provider-qualification.csv)
- [threat-control-matrix](threat-control-matrix.csv)
- [verification-catalog](verification-catalog.csv)
- [implementation-backlog](implementation-backlog.csv)
- [source-register](source-register.csv)
- [Validation report](validation-report.md)

## Architecture diagrams

- [System context](ai-assisted-game-asset-engineering-with-agent-harnesses-context.puml)
- [Extension architecture](ai-assisted-game-asset-engineering-with-agent-harnesses-extension.puml)
- [Module decomposition](ai-assisted-game-asset-engineering-with-agent-harnesses-modules.puml)
- [Multimodal provider architecture](ai-assisted-game-asset-engineering-with-agent-harnesses-providers.puml)
- [Provider selection](ai-assisted-game-asset-engineering-with-agent-harnesses-selection.puml)
- [Sprite production](ai-assisted-game-asset-engineering-with-agent-harnesses-sprite.puml)
- [3D asset production](ai-assisted-game-asset-engineering-with-agent-harnesses-mesh.puml)
- [Hybrid production](ai-assisted-game-asset-engineering-with-agent-harnesses-hybrid.puml)
- [Secure execution](ai-assisted-game-asset-engineering-with-agent-harnesses-secure-execution.puml)
- [Reference monitor](ai-assisted-game-asset-engineering-with-agent-harnesses-monitor.puml)
- [Information flow](ai-assisted-game-asset-engineering-with-agent-harnesses-information-flow.puml)
- [Artifact lifecycle](ai-assisted-game-asset-engineering-with-agent-harnesses-lifecycle.puml)
- [Generation sequence](ai-assisted-game-asset-engineering-with-agent-harnesses-generation.puml)
- [Approval sequence](ai-assisted-game-asset-engineering-with-agent-harnesses-approval.puml)
- [Artifact provenance](ai-assisted-game-asset-engineering-with-agent-harnesses-provenance.puml)
- [Promotion and rollback](ai-assisted-game-asset-engineering-with-agent-harnesses-promotion.puml)
- [Evaluation architecture](ai-assisted-game-asset-engineering-with-agent-harnesses-evaluation.puml)
- [Engine integration](ai-assisted-game-asset-engineering-with-agent-harnesses-engine.puml)
- [Deployment architecture](ai-assisted-game-asset-engineering-with-agent-harnesses-deployment.puml)
- [Implementation dependencies](ai-assisted-game-asset-engineering-with-agent-harnesses-roadmap.puml)

Render both PNG and SVG with the repository PlantUML workflow; do not generate JPG/JPEG. The PDF includes native editable views so the LaTeX build does not depend on a prior image-render commit. All views are proposed, not deployed topology.

## Build

From repository root: `make preflight` and `make build-category-data-systems`. For single-document build use the documented TEXINPUTS and latexmk flags. Generated PDF and rendered diagrams follow normal repository publishing; no successful build or deployment is implied.

Version 0.2 retains the original source basename to preserve diagram association and PDF links. It adds class-specific 3D acceptance, isolated DCC processing, independent geometry validation, explicit job/candidate transitions, engine-bound approval, the 90-attempt-per-modality pilot protocol, cost and recovery controls. All additions are proposed; no live generation, engine tests or production qualification are asserted.

### Additional version 0.2 artifacts

- [Class-specific acceptance policies](asset-acceptance-policy-matrix.csv)
- [30-case benchmark corpus plan](benchmark-corpus-specification.csv) — proposed case IDs, rights not yet cleared.
- [Provider qualification scorecard](provider-scorecard.csv) — no assigned scores.
- [External job reconciliation](ai-assisted-game-asset-engineering-with-agent-harnesses-job-reconciliation.puml)
- [Local GPU deployment](ai-assisted-game-asset-engineering-with-agent-harnesses-local-deployment.puml)
- [Cloud-native deployment](ai-assisted-game-asset-engineering-with-agent-harnesses-cloud-deployment.puml)
