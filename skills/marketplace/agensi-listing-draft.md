# Agensi listing draft — ALFRED Intelligence Skills

**Status: release-candidate listing draft. Owner-selected launch model: free. Submit only after the external and owner release gates in `skills/marketplace/agensi-readiness.md` are complete.**

## Listing name

ALFRED Intelligence Skills

Name availability has not been confirmed. Check the signed-in Agensi creator dashboard immediately before submission.\n\n## Listing model\n\nFree listing. No buyer price will be set for this launch. The owner has reserved USD 5 as a possible future paid price, but that price is not authorised for this release and must not be entered or published.

## Summary

Three focused AI agent workflows for document analysis, evidence-led research and software repository review, with traceable findings, safe handling of untrusted content and clear limitations.

## What it does

- Extracts facts, dates, figures and source locations from supplied documents.
- Compares documents and highlights missing, conflicting or unsupported information.
- Evaluates research sources and produces cited evidence briefs with counterevidence.
- Inspects software repositories, traces behaviour and investigates reproducible bugs.
- Produces structured findings, test plans and minimal change recommendations.

Each function must remain supported by the exact package uploaded to Agensi.

## Who it is for

- Researchers who need source-grounded summaries and evidence trails.
- Students and professionals comparing reports, policies and technical documents.
- Developers who need repository orientation, bug investigation and review planning.
- Teams seeking repeatable analytical workflows without a separate hosted ALFRED service.

## Description

### The problem

General-purpose agent prompts can produce inconsistent analysis, weak source traceability or overconfident conclusions. ALFRED Intelligence Skills provides three separate workflows that guide an agent through document analysis, research and codebase review.

### How it works

The package contains three independent SKILL.md instructions. A compatible agent host selects the relevant workflow and follows its process for scoping the task, gathering evidence, checking uncertainty and reporting limitations.

### Frameworks and tools

These are portable text instructions. They do not include an AI model, hosted service, API, external server or proprietary runtime. They rely on capabilities already available in the buyer's agent host.

### Why use this instead of prompting it yourself

The workflows define repeatable steps, evidence handling, safety boundaries, failure reporting and output expectations. They are intended to reduce omissions and improve consistency, not guarantee correctness.

### Use cases

- Extracting deadlines and obligations from supplied PDFs.
- Comparing policy or technical documents and reporting contradictions.
- Preparing research briefs with source dates and counterevidence.
- Mapping a repository and investigating a reproducible defect.
- Preparing a code review or test plan without making unauthorised edits.

### Known limitations

Results depend on the buyer's agent, model, context limits, tools and permissions. Document analysis requires the host to read supplied files. Web research requires an authorised browsing tool. Repository review requires authorised repository access. The skills do not guarantee factual accuracy, complete security auditing, successful test execution or compatibility with every agent.

## Technical details

One ZIP containing three SKILL.md files, each with its own name and description. No executable binaries, bundled dependencies, credentials, model weights, ALFRED Core source, hosted service or runtime are included.

## See it in action

**Example request**

Compare these two fictional policy extracts. Identify the deadline, eligibility criteria and evidence required. Do not assume missing details.

Document A, page 2: Applications must be received by 30 June 2026. Applicants must be enrolled full-time. Submit proof of enrolment and a signed application form.

Document B, page 4: Applications close on 15 July 2026. Applicants must be enrolled at least half-time. Submit proof of enrolment, a signed application form and a fee receipt.

**Illustrative result**

| Criterion | Document A | Document B | Finding |
|---|---|---|---|
| Deadline | 30 June 2026, page 2 | 15 July 2026, page 4 | Conflict. The extracts do not establish whether one supersedes the other. |
| Enrolment | Full-time, page 2 | At least half-time, page 4 | Eligibility differs. The measurement method is not specified. |
| Proof of enrolment | Required, page 2 | Required, page 4 | Common requirement. |
| Signed application form | Required, page 2 | Required, page 4 | Common requirement. |
| Fee receipt | Not stated, page 2 | Required, page 4 | Additional requirement in Document B. |

**Important limitation**

Neither extract establishes which document is authoritative, whether the later date is an amendment, or whether the fee receipt applies to every applicant. Confirm the governing policy with the issuing organisation before relying on either deadline.

This synthetic example demonstrates the intended output format. It is not a real policy determination.
