# ALFRED Skills release checklist

## Product and host behaviour
- [ ] Each skill has clear triggers and standalone instructions.
- [ ] Host requirements, tool dependencies and limitations are stated.
- [ ] Acceptance and adversarial-input cases pass on each named supported host.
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
- [ ] One ZIP per skill, with SKILL.md at archive root.
- [ ] Combined ZIP contains uniquely named SKILL.md files.
- [ ] ZIP opens and contains only intended text files.
- [ ] Metadata, file count, size, paths and checksums validated.
- [ ] Rebuilding from the same source produces identical package hashes.
- [ ] Release notes and support contact prepared.

## Agensi submission
- [ ] Creator Mode and profile completed in Agensi.
- [ ] Listing name checked in the signed-in dashboard.
- [ ] Listing fields meet current character and function-count limits.
- [ ] Listing claims match the exact submitted package.
- [ ] No prohibited off-platform links or alternative purchase paths in listing copy.
- [ ] Official Agensi security scan passed.
- [ ] Agensi manual review approved the listing.

## Free listing publication\n- [ ] Listing model is set to free; no price is entered.\n- [ ] Creator Mode and profile completed directly in Agensi.\n- [ ] Listing name availability confirmed in the live dashboard.\n- [ ] Official Agensi security scan passed.\n- [ ] Agensi manual review approved the listing.\n- [ ] Owner gives final publication approval.\n\n## Paid publication
- [ ] Legal seller identity and creator verification completed directly with Agensi.
- [ ] Payout method enabled and verified.
- [ ] India tax/GST treatment reviewed by a qualified CA.
- [ ] Trademark and third-party IP review completed.
- [ ] Owner explicitly approves price, terms and paid publication.

Do not mark external checks complete based on repository tests. Do not merge, publish, price or submit until the relevant owner and external gates are satisfied.
