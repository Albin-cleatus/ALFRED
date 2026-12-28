# ALFRED Skills

ALFRED Skills is a commercial product family of portable agent workflows, independently distributed from ALFRED Core.

## Products
- Document Intelligence — analyse supplied documents with traceable source locations.
- Research Intelligence — investigate questions using evaluated and cited evidence.
- Code Intelligence — inspect repositories and prepare evidence-based reviews and change plans.

## Commercial boundary
The project owner retains ownership of ALFRED Skills. Approved marketplaces may receive a non-exclusive distribution licence under their applicable creator agreement. Buyers receive a personal, non-transferable usage licence under applicable buyer terms.

ALFRED Core is separately owned and is not included, licensed or transferred by an ALFRED Skills purchase.

See COMMERCIAL-LICENCE.md. It is a draft requiring owner and legal review before sale.

## Development status
Version 0.1.0 is a development preview. Marketplace submission, pricing and commercial availability are not yet approved.

## Development-preview packages

The package builder creates one ZIP per skill and one combined three-skill pack. Each standalone archive places `SKILL.md` at its root and includes its Markdown reference templates. The combined pack contains three independently named SKILL.md files in separate folders with their references. All packages include a README and creator copyright notice. SHA-256 checksums are generated alongside the ZIPs.

Build locally from the repository root:

```bash
python skills/scripts/validate_skills.py
python skills/scripts/build_packages.py
python skills/scripts/security_preflight.py --json dist/skills/*.zip
```

The generated files are written to `dist/skills/`. GitHub Actions also builds
and uploads them as short-lived workflow artefacts for review. These are not
approved customer downloads and must not be sold or submitted to a marketplace.

## Evaluation and marketplace readiness

- `skills/marketplace/agensi-readiness.md` records the verified Agensi submission requirements and open gates.
- `skills/tests/evaluation-protocol.md` defines repeatable host/model behavioural testing and release thresholds.
- `skills/tests/test_package_builder.py` tests local ZIP path and payload checks.
- `skills/scripts/security_preflight.py` performs advisory local checks mapped to Agensi's eight published scan areas.
- `skills/tests/test_security_preflight.py` tests detection of secrets, prompt injection, network references and unexpected file types.
- `skills/tests/host-evaluation-record.md` records the limited ChatGPT GPT-6 smoke test and clearly identifies external hosts not yet tested.
- `skills/marketplace/legal-tax-ip-readiness.md` records the creator legal, tax, payout and IP gates.
- CI runs the package-builder and security-preflight tests before building and scanning preview ZIPs.

Static checks and unit tests do not establish agent behavioural reliability or Agensi approval. Run the host-level evaluation protocol and retain evidence before submission.
