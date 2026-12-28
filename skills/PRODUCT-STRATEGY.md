# ALFRED Skills — Product Strategy

## Positioning
Focused, portable workflows for compatible AI agents. ALFRED Skills are not the ALFRED Core application, an AI model, API or hosted service.

## Initial products
1. Document Intelligence — traceable analysis of supplied documents.
2. Research Intelligence — evidence-led research and source evaluation.
3. Code Intelligence — repository understanding, debugging and review planning.

## Customer promise
Clear workflows, transparent limitations, source traceability and safe handling of untrusted inputs. Do not promise guaranteed accuracy, autonomous execution or universal compatibility.

## Release gates
- Skill metadata follows the target marketplace's current format.
- Each skill works independently.
- Instructions do not assume unavailable tools.
- Acceptance and adversarial-input scenarios are tested on named host/model versions.
- Packages are reviewed for secrets, personal data, third-party IP and Core assets.
- Commercial licence and marketplace terms are approved by the owner.
- Listing copy accurately describes requirements and limitations.

## Versioning
Use semantic versioning. Patch releases fix defects without intended behaviour changes. Minor releases add backward-compatible workflows. Major releases change interfaces, supported formats or buyer rights.


## Marketplace readiness

The Agensi-specific requirements and current verification status are maintained in `marketplace/agensi-readiness.md`. Do not treat local validation as Agensi approval. Recheck live platform requirements before submission.


## Competitive research — Agensi marketplace

Reviewed public listings on 28 December 2026. This is a snapshot, not an exhaustive catalogue or a guarantee that names remain available.

### Direct competitive pressure

- Document Intelligence is already crowded. Existing listings advertise PDF/image extraction, exact page citations, deterministic financial arithmetic, local databases, OCR workflows and sizeable automated test suites.
- Research is crowded by evidence desks and research assistants that already advertise live web search, source retrieval, citation, counterevidence and evidence matrices.
- Code intelligence is crowded by read-only repository maps, line-level evidence, implementation-versus-documentation checks, security audits, pull-request reviews and multi-agent review systems.

### Positioning implication

A broad prompt-only trio is not a strong paid proposition. The product must not claim superiority based only on careful wording. Its differentiator should be a measurable, consistent evidence protocol across all three workflows:

1. Every material finding has a source locator or an explicit statement that no locator is available.
2. Every conclusion is classified as observed, calculated, inferred, contested or not established.
3. Conflicting evidence is preserved with no silent resolution.
4. Every action and test is reported only when the host confirms it.
5. Outputs follow stable schemas that can be checked and compared.
6. The skills default to least privilege and read-only operation.

### Product direction

Keep the three-skill pack as the current product candidate, but do not price or market it as industry-leading until it contains concrete reusable artefacts, deterministic validators where appropriate, realistic fixtures, and repeated host-level evaluation evidence. Prioritise a narrow, high-value use case for each skill over generic claims.

Potential specialist extensions should be validated against demand before development. Examples include technical-document compliance review, engineering research evidence synthesis, and implementation-to-requirements traceability. These are hypotheses, not proven market demand.

### Public listings reviewed

- Document Intelligence: https://www.agensi.io/skills/document-intelligence
- PDF Intelligence: https://www.agensi.io/skills/pdf-intelligence
- AI Document Intelligence: https://www.agensi.io/skills/ai-document-intelligence
- Deep Research Evidence Desk: https://www.agensi.io/skills/deep-research-evidence-desk
- Scout Research: https://www.agensi.io/skills/scout-research
- Repository Intelligence: https://www.agensi.io/skills/repository-intelligence
- Codebase Readonly Audit: https://www.agensi.io/skills/codebase-readonly-audit
- Prioritized Code Review: https://www.agensi.io/skills/prioritized-code-review

These listings are competitor examples only. Their claims are not independently verified.
