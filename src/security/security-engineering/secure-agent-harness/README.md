# Secure AI Agent Harness Engineering

Design-stage six-document reference suite. Read DOC-01 through DOC-06 in order; formal models and threat analysis inform implementation.

- DOC-01: [Secure AI Agent Harness Engineering: Classical Security Models, Reference Monitor Architecture, Information Flow Control, Confinement, and Formal Security Assurance](secure-agent-harness-engineering.tex)
- DOC-02: [Secure AI Agent Harness Architecture Description: Views and Beyond and ISO/IEC/IEEE 42010:2022](secure-agent-harness-ad.tex)
- DOC-03: [Security Design Patterns for AI Agent Harnesses: Reference Monitors, Capability-Based Authorization, Context Integrity, Confinement, and Secure Agent Delegation](agent-harness-security-patterns.tex)
- DOC-04: [Formal Security Models for AI Agent Harnesses: Protection Systems, Confidentiality, Integrity, Information Flow, Noninterference, and Security Invariants](agent-harness-formal-security-models.tex)
- DOC-05: [Threat Modeling and Security Assessment of AI Agent Harnesses: Attack Surfaces, Trust Boundaries, Abuse Cases, Security Controls, and Residual Risk](agent-harness-security-assessment.tex)
- DOC-06: [Secure AI Agent Harness Reference Implementation: Python Architecture, Policy Enforcement, Capability Security, Sandboxed Execution, and Verification](secure-agent-harness-reference.tex)

Run `latexmk -pdf -interaction=nonstopmode -halt-on-error <document>.tex` from this directory. Run `python -m unittest -v` in reference-implementation. Run `python formal-models/explore.py`. See supporting-artifacts for source register and actual verification evidence. PNG and SVG previews were generated with Graphviz from equivalent DOT models; PlantUML sources require separate rendering. No JPG/JPEG. Do not distribute input PDFs. No production security claim. Repository source location: `src/security/security-engineering/secure-agent-harness/`. PDFs are built by repository CI and published through Pages.

See [diagram index](diagrams/README.md) and [implementation report](supporting-artifacts/implementation-report.md).
