# Contributing to ALFRED

ALFRED is currently a documentation preview of an experimental local-first assistant. The runnable source is not yet public.

## Useful contributions

- Correct inaccurate or unclear documentation.
- Report broken screenshot or documentation links.
- Suggest measurable acceptance criteria for proposed capabilities.
- Discuss reproducible local inference and evaluation methods.

Before opening an issue, check the [roadmap](docs/ROADMAP.md) and [benchmark notes](docs/BENCHMARKS.md).

## Reporting a problem

Include the affected document or capability, the observed behavior, the expected behavior, and a minimal reproduction where possible. For runtime observations, record the model, context configuration, hardware, software version and timing boundaries. Distinguish observed output from model-generated claims.

Do not attach credentials, private conversations, memory databases or raw recovery archives. Review [security boundaries](docs/SECURITY.md).

## Submitting documentation changes

1. Create a branch from the current default branch.
2. Keep each pull request focused on a coherent change.
3. Run `python scripts/check_docs.py` to verify local Markdown links, images, and single-line reference definitions. Use `python -m unittest discover -s scripts` to run the checker regressions.
4. Label historical evidence, scoped demonstrations and proposed capabilities clearly.
5. Describe what changed, how it was checked and any remaining limitations in the pull request.

A passing component test is not proof of whole-system acceptance. Avoid unsupported performance or autonomy claims.

Documentation contributions must be suitable for distribution under the [MIT License](LICENSE). The full application source-code contribution process and licensing terms will be documented when a runnable subset is released.
