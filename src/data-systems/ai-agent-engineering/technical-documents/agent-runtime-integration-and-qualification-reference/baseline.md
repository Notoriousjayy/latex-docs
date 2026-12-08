# Inspected baseline

Implementation: [5808372c0c659dcad72296b80af636100d229d3b](https://github.com/Notoriousjayy/engineering-agent-harness/tree/5808372c0c659dcad72296b80af636100d229d3b) (main). Documentation: [81dae379a83df308ef30874a10804173e329e534](https://github.com/Notoriousjayy/latex-docs/tree/81dae379a83df308ef30874a10804173e329e534) (main). No implementation changes.

| File | Observed | Status |
|---|---|---|
| pyproject.toml / uv.lock | Python 3.11+, no runtime dependencies | implemented |
| domain/model.py | Task, Budget, Provider, Extension, State, TRANSITIONS | implemented |
| domain/ports.py | ContextSource, ArtifactStore, StateStore | implemented |
| application/engine.py | _resolve rejects external execution, _run verifies digest and exact gate set | implemented offline |
| application/registry.py | explicit registration | implemented |
| application/security.py | artifact.write only | partial |
| adapters/local.py | FileContext, SQLiteStore, LocalArtifacts | trusted local only |
| adapters/providers.py | FakeProvider, IsolatedRunner protocol, CodexProvider, ClaudeCodeProvider | mocked native |
| cli.py | four extensions registered; doctor native false | implemented offline |
| tests/test_harness.py | fixture, traversal, resume tests | inspected, not executed here |
| docs/security/threat-model.md | trusted local boundary; no OS isolation | documented |
| .github/workflows/ci.yml | offline unit and smoke tests | inspected, not executed here |

The implementation-status document is stale in its remote repository and extension count; CLI is more specific evidence. Exact release flags, live isolation, approval services and native adapters remain unqualified.
