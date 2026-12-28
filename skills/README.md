# ALFRED Skills

ALFRED Skills is a product family of portable agent workflows, developed and distributed separately from ALFRED Core.

## Included skills

- **Document Intelligence** analyses supplied documents and records traceable source locations.
- **Research Intelligence** investigates questions using evaluated sources, counterevidence and citations.
- **Code Intelligence** inspects repositories and prepares evidence-based reviews and change plans.

Each skill is independently named and described in its YAML frontmatter. The combined pack contains all three skills. Standalone packages are also built for separate distribution.

## Product boundary

ALFRED Core is separate and is not included, licensed or transferred by these packages. The packages contain text instructions and Markdown references only. They do not contain an AI model, hosted service, API, credentials, private runtime assets or bundled third-party dependencies.

## Marketplace launch decision\n\nThe owner has selected a free initial Agensi listing under the name **ALFRED Intelligence Skills**. No price is authorised for this launch. USD 5 is recorded only as a possible future paid price, subject to separate approval. Intended host evaluation targets are Claude Code, Codex CLI, Cursor and other SKILL.md-compatible hosts; compatibility must not be claimed until verified on each host.\n\n## Version and release status

Current version: **0.2.0-rc.1**.

This is a release candidate prepared for validation and marketplace review. It is not an Agensi-approved listing, a public production release or a guarantee of compatibility with every agent host. Do not advertise marketplace approval or accept payment until the external review, creator verification, legal and tax checks, and owner release decision are complete.

## Build and verify

Run from the repository root:

```bash
python skills/scripts/validate_skills.py
python -m unittest discover -s skills/tests -p 'test_*.py'
python skills/scripts/build_packages.py
python skills/scripts/security_preflight.py --json dist/skills/*.zip
```

The builder writes standalone packages, a combined three-skill pack and SHA-256 checksums to `dist/skills/`. ZIP timestamps and file ordering are normalised to support repeatable builds from identical source content.

## Evaluation and external approval

- `skills/tests/evaluation-protocol.md` defines repeatable host/model behavioural testing.
- `skills/tests/host-evaluation-record.md` records the limited ChatGPT GPT-6 smoke test and identifies external hosts not yet tested.
- `skills/marketplace/agensi-readiness.md` records published Agensi requirements and outstanding gates.
- `skills/marketplace/legal-tax-ip-readiness.md` records legal, intellectual-property, payout and India tax questions.
- `skills/scripts/security_preflight.py` is an advisory local scanner. It is not Agensi's official security scan.

A successful local build is not marketplace approval. Agensi's official scan and manual review, creator onboarding and the owner's final decision remain separate requirements.
