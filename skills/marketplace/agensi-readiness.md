# Agensi readiness and compliance matrix

Research checked: 28 December 2026. Recheck the live documentation and Terms immediately before submission because platform rules can change.

## Verified Agensi requirements

| Requirement | Current published rule | ALFRED action |
|---|---|---|
| Upload format | One ZIP containing one or more SKILL.md files | Combined skill-pack ZIP built and inspected |
| Frontmatter | Each SKILL.md needs valid YAML frontmatter with name and description | Three unique skill names and descriptions validated |
| Listing content | New listings must state 3 to 6 real functions, each beginning with a verb | Listing draft contains five verb-led functions |
| Listing fields | Name, summary, description; see-it-in-action example recommended; compatibility note | Draft prepared; dashboard character limits still need checking |
| ZIP size | Website upload up to 50 MB; package up to 1,000 files | Builder enforces size and file-count limits |
| Pack size | Up to 50 skills in a pack | Three skills are within limit |
| File types | Text files are delivered; executables and suspicious binary files can fail review | Customer packages contain Markdown only |
| Dependencies | No node_modules, site-packages or Python virtual environments | No customer runtime dependencies are packaged |
| Links and paths | No symlinks or paths outside package; restricted filenames | Builder and preflight reject unsafe paths and symlinks |
| Security scan | Eight checks: structure, file types, dangerous commands, secrets, environment access, network access, obfuscation and prompt injection | Local heuristic preflight passes; official Agensi scan remains outstanding |
| Manual review | Every new listing is manually reviewed after scanning | Not yet submitted |
| Rights | Creator warrants original authorship or sufficient distribution rights | Provenance and third-party rights review still required |
| Creator ownership | Creator retains full ownership; Agensi receives a non-exclusive worldwide platform licence | Creator notice reflects the published platform licence; legal review still required |
| Buyer rights | Agensi buyer licence is permanent, personal and non-transferable; copying, saving, exporting, redistribution and resale are prohibited | Listing copy does not add a conflicting buyer licence |
| Payout | Paid listings require enabled payout method; Stripe Connect in specified regions, Zoneless USDC elsewhere | Creator onboarding and payout verification not performed |
| Revenue | Creator 70% and Agensi 30% of net sale price excluding VAT or sales tax | No earnings claims made |
| Refunds | Creator share may be reversed for qualifying refunds, chargebacks or fraud | Owner must account for refund exposure |
| Off-platform promotion | Listing text cannot link buyers to external sites or alternative versions | Listing draft contains no external purchase path |
| Name collision | Names must be distinct from existing listings | Dashboard availability check not performed |

## Owner decisions recorded on 28 December 2026

- Listing name: ALFRED Intelligence Skills.
- Launch model: free. No buyer price is to be set for this release.
- Future paid-price note: USD 5 is a possible later price only; it is not authorised for this free launch.
- Intended host evaluation targets: Claude Code, Codex CLI, Cursor and other compatible hosts. This is a target list, not a verified compatibility claim.
- Creator ownership confirmation: the owner has confirmed that they own the submitted ALFRED Skills work and have authority to prepare the submission. This self-attestation does not replace provenance checks or third-party rights review.
- Submission preparation authority: granted. This does not authorise acceptance of legal terms, identity verification, or public publication.

## 0.2.0-rc.1 repository verification

Completed on 28 December 2026 for commit `2c969f9e16f700aa8190ceda800ac96949c52db3` (the earlier release-candidate baseline):

- GitHub Actions documentation checks passed.
- Skill metadata and package-builder test workflows passed.
- Release-candidate package build completed and uploaded as workflow artifact 18026074357.
- All four generated ZIPs were inspected. The combined pack contains three uniquely named SKILL.md files; each standalone archive contains one root SKILL.md.
- Local eight-point heuristic preflight returned PASS for all four ZIPs with no findings.
- SHA-256 values in the package manifest were independently recomputed and matched.
- The package builder uses normalised ZIP timestamps and ordering for reproducible output. A follow-up remediation branch adds stricter validation and must be revalidated independently before replacing this baseline.

This verification is repository-level evidence only. It does not certify agent behaviour, rights ownership, creator identity, tax treatment or Agensi acceptance.

## Free launch and creator onboarding

Agensi's creator FAQ states that a payout method is not required for a free listing. Creator account setup, Creator Mode/profile completion, listing-name availability, the official security scan and manual review remain necessary. Confirm current requirements in the live dashboard. Paid payout onboarding and India tax/GST review are deferred until a paid listing is proposed.

## Current creator location and payout path

Agensi's current payout documentation lists Stripe Connect for the EEA, UK, Switzerland, Gibraltar, US and Canada, and Zoneless for other countries. India therefore appears to use the Zoneless route under the current documentation. This is not proof that an individual account will pass Zoneless verification. Complete official onboarding and confirm eligibility before setting a paid listing live.

USDC payouts use the Solana network. Wallet transfers are irreversible. The creator must verify wallet compatibility, identity checks, tax reporting obligations and local legal requirements before enabling this route.

## Product-specific controls

- ALFRED Core is excluded from every package.
- No private runtime, credentials, model weights, personal data, logs or unrelated repository assets are included.
- No external download, clone-and-run, remote installer or hosted server dependency is required.
- No scripts or binaries are included in customer ZIPs.
- Skills must clearly state when host tools are unavailable.
- A skill must not claim that an action, source inspection or test occurred unless the host confirms it.
- Local preflight checks are advisory. Only Agensi can provide the official scan score and manual approval.

## Open gates before a free submission

1. Complete Agensi Creator Mode and profile onboarding directly in the dashboard.
2. Check that ALFRED Intelligence Skills is available and sufficiently distinct in the live listing-name checker.
3. Complete repeatable host evaluations on Claude Code, Codex CLI and Cursor, recording versions and results. Other compatible hosts must be evaluated before being claimed as tested.
4. Complete provenance and third-party intellectual-property review, including brand/trademark clearance.
5. Confirm the exact final ZIP and listing copy; then submit the package for Agensi's official security scan and manual review.
6. Review the live platform terms before accepting them.
7. Obtain the owner's final approval before public publication.

## Open gates before a paid submission

1. Confirm the creator's legal seller identity and complete Creator Mode/profile onboarding.
2. Complete payout identity verification and confirm the method is enabled for the creator's account.
3. Check listing-name uniqueness in the signed-in Agensi dashboard.
4. Test all three skills on the intended agent hosts and model versions, with at least two recorded runs per case and host.
5. Review third-party intellectual property and ensure the creator has sufficient rights to distribute every included item.
6. Confirm current Agensi Terms, refund exposure, revenue split and self-billing details.
7. Obtain qualified legal and India tax/GST review where needed.
8. Submit the exact release candidate for Agensi's official security scan and manual review.
9. Obtain the owner's explicit approval before paid publication, pricing or final release.


## Direct Agensi guidance received by email on 29 December 2026

Joeri Brons replied to the creator's submission questions from `joeri@agensi.io`:

- Each independently listed skill should be submitted as its own listing with a ZIP containing its own root-level `SKILL.md` and valid frontmatter. The three standalone packages and three standalone listing drafts are prepared for this route.
- Alternatively, the combined three-skill ZIP can be submitted as a single listing. It is not automatically three separate listings.
- Agensi does not offer or promise creator certificates, badges, spotlights, interviews, newsletters or social promotion under its current creator policy. Do not imply these are available or guaranteed.
- Featured placement is determined by demand after a listing is live and cannot be promised.
- Search visibility depends substantially on how well the listing name, tags and description match user searches. The optional skill metadata and verb-led listing copy are prepared to support clear discovery.
- Listing descriptions cannot link to external websites, including the creator's repository. Put the GitHub URL on the creator profile instead.
- Only state host compatibility that has actually been verified.

The reply is guidance from Agensi staff, not formal approval of any ALFRED listing. No submission or publication has occurred. The owner may choose one combined listing or three independent listings; confirm the preferred route before uploading because this affects listing count and presentation.

## Primary sources

- Agensi Terms of Service: https://www.agensi.io/terms
- Creator quickstart: https://www.agensi.io/docs/creator-quickstart
- Package your skill: https://www.agensi.io/docs/packaging
- Submit on the website: https://www.agensi.io/docs/submit-on-the-website
- Security and Trust & Safety: https://www.agensi.io/docs/security
- Earnings and payouts: https://www.agensi.io/docs/earnings-and-payouts
- Creator FAQ: https://www.agensi.io/docs/creator-faq

## 0.2.0-rc.2 remediation verification

The remediation candidate is maintained on `skills/release-readiness-remediation` and proposed in draft PR #8. Its current verification evidence is recorded against the exact PR head and latest successful build artifact; re-check the PR checks after every subsequent commit.

- Optional Agensi listing metadata (`summary`, `version`, `tags`, `keywords`, `use_cases`) is included in each skill's frontmatter in addition to required `name` and `description`.
- The local validator and package builder validate the supported metadata subset.
- Standalone ZIP verification requires exactly one root-level `SKILL.md`; the combined ZIP contains three uniquely named skills in separate folders.
- Archive validation rejects non-canonical/traversal paths, symlinks, encrypted members, duplicate paths/names, non-Markdown payloads, invalid UTF-8, corrupt ZIPs and archives above the configured decompressed-size limit.
- CI regression tests cover frontmatter errors, symlinks, nested standalone skills, path traversal and corrupt archives.
- CI runs the build and local eight-point heuristic preflight. CI rebuilt the complete package set twice and compared the generated SHA-256 manifests; the comparison passed.
- The latest inspected build artifact is `alfred-skills-0.2.0-rc.2` (push workflow run 52541388365; artifact 18152259742; PR head `83fb46888b225c8c5d96750c844fa437c7a5ee4b`). The outer ZIP and all four inner ZIPs opened successfully; embedded SHA-256 values matched independently recomputed hashes.

These are local repository checks, not Agensi's official scan or manual approval. Host compatibility, IP provenance, legal clearance, owner decisions and external creator onboarding remain open.

- Latest checks for the current remediation head: package build/security preflight passed (run 52541388365), validation passed on push (run 52541377368), and documentation checks passed (run 52541388222). The corresponding PR package and documentation checks also passed.
- The package workflow ran 21 unit tests successfully and passed the full-package reproducibility comparison.


## Preliminary brand and trademark risk check — 30 December 2026

A public secondary-index search surfaced a potentially relevant Indian application for the exact word mark **ALFRED AI**:

- Indian application **8048921**, filed 8 October 2026, Class 42, described as covering AI consultancy, technology consultancy and AI-as-a-service; the indexed status is "Ready for Examination" and the listed applicant is Yatharth Miglani. This is an unverified secondary-source record, not a legal clearance opinion.
- The same search surfaced other ALFRED marks in unrelated classes. Similarity and conflict depend on the actual goods/services, priority, territory and use; an unrelated-class registration does not itself decide availability.
- The official IP India public-search entry point is linked below. Its search workflow may require OTP/CAPTCHA and the exact application status and underlying specification must be checked there.

**Release gate:** Do not treat "ALFRED", "ALFRED AI" or "ALFRED Intelligence Skills" as trademark-cleared. Before public branding, have an Indian trademark professional search the exact and similar marks in relevant software/AI classes (especially Classes 9 and 42), review the US/international territories where the product will be promoted, and advise whether the existing name should be retained, qualified or changed. No trademark application or legal filing has been made.

- Official IP India search guidance: https://ipindia.gov.in/trade-marks-before-you-apply-search-existing-trademarks
- Secondary record to verify against the official register: https://www.registerkaro.in/trademark-search/alfred-ai-8048921

The current Agensi creator quickstart also says to complete Creator Mode and a profile (name, bio, avatar and profile link); every new listing receives a security scan and human review. This onboarding is still not completed, and no official Agensi scan result exists for this release candidate.
