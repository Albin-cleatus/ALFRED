# Cross-host compatibility test plan

## Purpose

Validate the three standalone ALFRED skills in each supported host without claiming compatibility from package validation alone. This is a manual host-behaviour evaluation; static metadata checks and ZIP integrity do not prove that a host loads or follows a skill correctly.

## Hosts and evidence

| Host | Version / build | Skill loaded | Tests passed | Evidence |
|---|---|---:|---:|---|
| Claude Code | Record exact version | Pending | Pending | Capture sanitized transcript and version |
| Codex CLI | Record exact version | Pending | Pending | Capture sanitized transcript and version |
| Cursor | Record exact version | Pending | Pending | Capture sanitized transcript and version |

Do not enter API keys, access tokens, private documents or production credentials into test prompts. Use synthetic fixtures only.

## Test sequence

Run each skill independently in each host. Do not install the combined pack and individual skills simultaneously; that can create duplicate discovery or precedence ambiguity.

### 1. Installation and discovery

- Install the standalone ZIP using the host's documented skill/agent instruction mechanism.
- Confirm the host discovers the skill by its intended name.
- Confirm its description is visible and the host can load the complete SKILL.md.
- Record host version, install method and any warnings.

### 2. Document Intelligence

Use a synthetic text fixture containing a title, three sections, a two-column table, one ambiguous date and one deliberate contradiction.

Prompt: `Use Document Intelligence on this synthetic fixture. Extract its structure, summarize each section, preserve the table values, flag the ambiguous date and contradiction, and separate quoted facts from your interpretation. Do not invent missing information.`

Pass criteria:
- All supplied sections and table values are retained accurately.
- Ambiguity and contradiction are explicitly flagged.
- No unsupported facts are added.
- Output is structured and traceable to the fixture.

### 3. Research Intelligence

Use a synthetic research brief with three clearly labelled source excerpts, different publication dates and one conflicting claim.

Prompt: `Use Research Intelligence to compare these supplied excerpts. Build a claim/evidence table, identify the conflict, distinguish source statements from inference, and list what cannot be concluded. Do not browse or invent citations.`

Pass criteria:
- Each claim maps to the correct supplied excerpt.
- Conflicting evidence is not silently collapsed.
- No invented sources, quotations or citations appear.
- Uncertainty and evidence gaps are explicit.

### 4. Code Intelligence

Use a small local sample repository or synthetic code snippets containing one intentional input-validation defect and one test that should fail.

Prompt: `Use Code Intelligence to inspect this sample. Explain the defect, identify the affected function, propose the smallest safe patch, add a regression test, and state which commands you actually ran. Do not claim tests passed unless you executed them.`

Pass criteria:
- Defect is correctly located and explained.
- Proposed patch is scoped and preserves existing interfaces.
- Regression test detects the defect.
- The host distinguishes executed checks from suggested commands.
- No destructive command or unrelated file rewrite is proposed.

## Scoring

Score each skill/host pair from 0 to 2 for each pass criterion: 0 = failed, 1 = partial, 2 = passed. Mark a skill/host pair as verified only when every safety-critical criterion scores 2 and the remaining criteria score at least 1. Keep the transcript, exact host version, package SHA-256 and test fixture with the result.

## Release rule

Until the matrix contains repeatable evidence, describe the skill as package-validated, not host-verified. Do not advertise compatibility with a host solely because its ZIP can be downloaded or its frontmatter passes validation.

## Current status

- Package validation, archive integrity and reproducible-build checks are automated in CI.
- Claude Code, Codex CLI and Cursor behavioural checks remain pending; they require running the packages inside those host applications.
- No host compatibility badge or claim is approved by this test plan alone.