# ALFRED Skills release-readiness checklist

This checklist tracks readiness only. A checked local item is not marketplace approval.

## Product and host behaviour
- [ ] Each skill has clear triggers and standalone instructions.
- [ ] Host requirements, tool dependencies and limitations are stated.
- [ ] Acceptance and adversarial-input cases pass on each named intended host.
- [ ] Every critical evaluation case passes at least twice per host/model combination.
- [ ] Non-critical cases meet the evaluation protocol threshold.
- [ ] No unsupported accuracy, autonomy or compatibility claims.

## Security and intellectual property
- [ ] No credentials, personal data, private logs or ALFRED Core assets.
- [ ] Package contents and repository history reviewed for secrets and private material.
- [ ] Prompt-injection and untrusted-input scenarios tested.
- [ ] Third-party text, code, assets, datasets, trademarks and licences reviewed.
- [ ] Creator has sufficient rights to distribute every included item.
- [ ] Owner-approved distribution and buyer-licence position confirmed against Agensi terms.
- [ ] Agensi terms reviewed for IP grant, exclusivity, sublicensing, takedowns, refunds, fees and payouts.

## Packaging and reproducibility
- [x] One ZIP per skill, with `SKILL.md` at archive root.
- [x] Combined ZIP contains three uniquely named `SKILL.md` files in separate directories.
- [x] ZIP opens and contains only intended text files.
- [x] Metadata, file count, size, paths, decompressed size and checksums validated.
- [ ] Rebuilding from the same source produces identical package hashes (full-package CI comparison pending).
- [ ] Release notes and support contact prepared.

## Agensi submission
- [ ] Creator Mode and profile completed in Agensi.
- [ ] Listing name checked in the signed-in dashboard.
- [ ] Listing fields meet current character and function-count limits.
- [ ] Listing claims match the exact submitted package.
- [ ] No prohibited off-platform links or alternative purchase paths in listing copy.
- [ ] Official Agensi security scan passed.
- [ ] Agensi manual review approved the listing.
- [ ] Owner gives final publication approval.

## Paid publication (not authorised for this release)
- [ ] Legal seller identity and creator verification completed directly with Agensi.
- [ ] Payout method enabled and verified.
- [ ] India tax/GST treatment reviewed by a qualified CA.
- [ ] Trademark and third-party IP review completed.
- [ ] Owner explicitly approves price, terms and paid publication.

Do not mark external checks complete based on repository tests. Do not merge, publish, price or submit until the relevant owner and external gates are satisfied.
