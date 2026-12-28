# Agensi readiness and compliance matrix

Research checked: 28 December 2026. Recheck the live documentation and Terms immediately before submission because platform rules can change.

## Verified Agensi requirements

| Requirement | Current published rule | ALFRED action |
|---|---|---|
| Upload format | One ZIP containing one or more SKILL.md files | Build a combined skill-pack ZIP and validate its contents |
| Frontmatter | Each SKILL.md needs valid YAML frontmatter with name and description | Validate YAML and unique names for all three skills |
| Listing content | New listings must state 3 to 6 real functions, each beginning with a verb | Listing draft contains five verb-led functions |
| Listing fields | Name, summary, description; see- it-in-action example recommended; compatibility note | Prepare field-by-field draft and verify character limits in dashboard |
| ZIP size | Website upload up to 50 MB; package up to 1,000 files | Enforce size and file-count limits locally |
| Pack size | Up to 50 skills in a pack | Three skills are within limit |
| File types | Text files are delivered; executables and suspicious binary files can fail review | Keep this product text-only |
| Dependencies | No node_modules, site-packages or Python virtual environments | Do not package development environment |
| Links and paths | No symlinks or paths outside package; restricted filenames | Reject symlinks and unsafe names |
| Security scan | Eight checks: structure, file types, dangerous commands, secrets, environment harvesting, network access, obfuscation and prompt injection | Add local preflight checks; Agensi's scan remains authoritative |
| Manual review | Every new listing is manually reviewed after scanning | Do not describe local checks as approval |
| Rights | Creator warrants original authorship or sufficient distribution rights | Maintain provenance and third-party rights review |
| Creator ownership | Creator retains full ownership; Agensi receives a non-exclusive worldwide platform licence | Creator notice names Albin Cleatus and reflects platform licence |
| Buyer rights | Agensi buyer licence is permanent, personal and non-transferable; copying, saving, exporting, redistribution and resale are prohibited | Do not add conflicting buyer licence terms |
| Payout | Paid listings require enabled payout method; Stripe Connect in specified regions, Zoneless USDC elsewhere | Confirm identity verification and payout eligibility in Creator Studio |
| Revenue | Creator 70% and Agensi 30% of net sale price excluding VAT or sales tax | Do not use gross-price revenue claims |
| Refunds | Creator share may be reversed for qualifying refunds, chargebacks or fraud | Include refund reserve in financial planning |
| Off-platform promotion | Listing text cannot link buyers to external sites or alternative versions | Keep listing copy free of external links |
| Name collision | Names must be distinct from existing listings | Check the live marketplace before submission |

## Current creator location and payout path

Agensi's current payout documentation lists Stripe Connect for the EEA, UK, Switzerland, Gibraltar, US and Canada, and Zoneless for other countries. India therefore appears to use the Zoneless route under the current documentation. This is not proof that an individual account will pass Zoneless verification. Complete the official onboarding and confirm eligibility before setting a paid listing live.

USDC payouts use the Solana network. Wallet transfers are irreversible. The creator must verify wallet compatibility, identity checks, tax reporting obligations and any local legal requirements before enabling this route.

## Product-specific controls

- ALFRED Core is excluded from every package.
- No private runtime, credentials, model weights, personal data, logs or unrelated repository assets.
- No external download, clone-and-run, remote installer or hosted server dependency.
- No scripts or binaries are required by the current three skills.
- Skills must clearly state when host tools are unavailable.
- A skill must not claim that an action, source inspection or test occurred unless the host confirms it.
- Local preflight checks are advisory. Only Agensi can provide the official scan score and manual approval.

## Open gates before a paid submission

1. Confirm the creator's exact legal name and seller profile details.
2. Complete Zoneless identity and payout verification if India remains the creator's country of residence.
3. Check listing-name uniqueness in Agensi.
4. Run local package, metadata, file-type, path, secret and prompt-injection checks.
5. Test all three skills on named agent hosts and model versions with recorded results.
6. Review third-party intellectual property and ensure all package content is original or properly licensed.
7. Confirm current Agensi Terms, refund exposure, revenue split and self-billing details.
8. Obtain qualified legal and tax review where needed.
9. Owner approval is required before upload, paid publication, pricing or release.

## Primary sources

- Agensi Terms of Service: https://www.agensi.io/terms
- Creator quickstart: https://www.agensi.io/docs/creator-quickstart
- Package your skill: https://www.agensi.io/docs/packaging
- Submit on the website: https://www.agensi.io/docs/submit-on-the-website
- Security and Trust & Safety: https://www.agensi.io/docs/security
- Earnings and payouts: https://www.agensi.io/docs/earnings-and-payouts
- Creator FAQ: https://www.agensi.io/docs/creator-faq
