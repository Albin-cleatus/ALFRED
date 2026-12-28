# Agensi listing draft — ALFRED Intelligence Skills

**Status: pre-submission draft. Do not submit until the product and creator checks are complete.**

## Listing name

ALFRED Intelligence Skills

Check name availability in Agensi before submission. Agensi rejects names that conflict with existing listings or are too similar to proven listings.

## Summary

Three focused AI agent workflows for document analysis, evidence-led research and software repository review, with traceable findings, safe handling of untrusted content and clear limitations.

## What it does

- Extracts facts, dates, figures and source locations from supplied documents.
- Compares documents and highlights missing, conflicting or unsupported information.
- Plans research, evaluates source quality and produces cited evidence briefs.
- Reviews code repositories, traces behaviour and investigates reproducible bugs.
- Produces structured findings, test plans and minimal change recommendations.

Each claim above must remain supported by the exact files in the submitted ZIP.

## Who it is for

- Researchers who need source-grounded summaries and evidence trails.
- Students and professionals comparing reports, policies and technical documents.
- Developers who need repository orientation, bug investigation and review planning.
- Teams that want repeatable analytical workflows without a separate hosted ALFRED service.

## Description

### The problem

General-purpose agent prompts often produce inconsistent analysis, weak source traceability or overconfident conclusions. ALFRED Intelligence Skills provides three separate workflows that guide an agent through document analysis, research and codebase review.

### How it works

The ZIP contains three independent SKILL.md instructions. The agent selects the relevant workflow and follows its process for scoping the task, gathering evidence, checking uncertainty and reporting limitations.

### Frameworks and tools

The skills are portable text instructions. They do not include an AI model, hosted service, API, external server or proprietary runtime. They use only capabilities already available in the buyer's agent host.

### Why use this instead of prompting it yourself

The workflows define repeatable steps, evidence handling, safety boundaries, failure reporting and output expectations. They are intended to reduce omissions and improve consistency, not guarantee correctness.

### Use cases

- Extracting deadlines and obligations from supplied PDFs.
- Comparing policy or technical documents and reporting contradictions.
- Preparing research briefs with source dates and counterevidence.
- Mapping a repository and investigating a reproducible defect.
- Preparing a code review or test plan without making unauthorised edits.

### Known limitations

Results depend on the buyer's agent, model, context limits, tools and permissions. Document analysis requires the host to read the supplied files. Web research requires an authorised browsing tool. Repository review requires authorised repository access. The skills do not guarantee factual accuracy, complete security auditing, successful test execution or compatibility with every agent.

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
| Deadline | 30 June 2026, page 2 | 15 July 2026, page 4 | Conflict. Document B gives a date 15 days later. The documents do not explain whether one supersedes the other. |
| Enrolment | Full-time, page 2 | At least half-time, page 4 | Eligibility differs. Document B appears broader, but the documents do not define how enrolment status is measured. |
| Proof of enrolment | Required, page 2 | Required, page 4 | Common requirement. |
| Signed application form | Required, page 2 | Required, page 4 | Common requirement. |
| Fee receipt | Not stated, page 2 | Required, page 4 | Additional requirement in Document B. |

**Important limitation**

Neither extract states which document is authoritative, whether the later date is an amendment, or whether the fee receipt applies to every applicant. Those points remain unresolved. Confirm the governing policy with the issuing organisation before relying on either deadline.

This example is synthetic and demonstrates the intended output format. It is not a real policy determination.

