# Creator legal, IP and tax readiness memo

Prepared: 28 December 2026
Creator attribution supplied: Albin Cleatus\nOwner confirmation: on 28 December 2026, the creator confirmed ownership of the ALFRED Skills work and granted authority to prepare the Agensi submission. This is a creator attestation, not independent verification of every source, contribution or third-party right.
Jurisdictional working assumption: creator is based in India. Confirm with creator and payout provider.

This memo is a research checklist, not legal, tax, accounting or financial advice. It does not determine tax residence, business status, GST registration, export classification or VDA treatment.

## 1. Agensi contract position
Agensi Terms were checked on 28 December 2026. The live page says last updated 17 December 2026.
- Section 8.1: creators retain full ownership. Listing grants Agensi a non-exclusive, worldwide licence to display, distribute and deliver the skill through the platform and agent connection.
- Section 8.2: buyers receive a permanent, personal, non-transferable licence to use through their agent and may not copy, save, export, redistribute, resell, sublicense or share the skill or contents.
- Section 6.3: creator warrants original authorship or sufficient rights, non-infringement, no malicious code/backdoors and accurate listing claims.
- Section 6.3a: listings must not direct buyers off-platform to another version, repository, hosted service, download or checkout.
- Section 6.3b: names may be rejected if they match a live listing after normalisation or are 80% or more like a proven listing of another creator.
- Sections 6.4 and 7.1: creator receives 70% of net sale price excluding VAT/sales tax; Agensi retains 30%. Qualifying refunds, chargebacks and fraud can reverse the creator share.
- Section 7.5: Agensi issues self-billed invoices for creator revenue share. Creator must keep legal name, business details, country and tax/VAT registration details accurate and remains responsible for own taxes.
The repository ownership notice reflects these terms and must be checked again immediately before submission. Creator attribution is not a substitute for verifying the legal seller identity requested by Agensi.

## 2. Identity and payout
Agensi describes Stripe Connect or Zoneless for USDC on Solana. Zoneless is independent and may require additional information, decline or suspend payout, or require Stripe Connect instead.
- USDC payouts go to the wallet recorded with Zoneless on Solana.
- Transfers are irreversible; creator is responsible for wallet address, wallet security and network compatibility.
- Current terms state a 14-day pending period and a USD 3.50 payable threshold, subject to holds and enabled payout status.
- Identity verification must be completed, not merely started. The terms include a 12-month lapse rule for unclaimed payable earnings, subject to the stated exception.
Owner actions: sign in to Agensi, enable Creator Mode, complete profile, start Zoneless only from Agensi dashboard, review Zoneless terms/privacy, complete identity checks directly, use a wallet that explicitly supports USDC on Solana, verify network/address, and confirm payout status is enabled before paid publication.
Never disclose a seed phrase or private key to Agensi, Zoneless, ChatGPT or anyone else. No identity or payout verification has been performed in this project workspace.

## 3. India tax and GST questions for a qualified CA
Do not assume the payout is automatically an export of services merely because Agensi is in the Netherlands or pays in USDC. Export treatment requires statutory conditions, including supplier location, recipient location, place of supply, permitted receipt of consideration and distinct-establishment condition. Agensi's merchant-of-record and self-billing structure must be reviewed to identify the actual recipient of the creator's supply.
Income tax: retain self-billed invoices, sales reports, payout statements, refund/chargeback adjustments and wallet transaction records. The income head depends on actual contract, activity, frequency and facts. Do not assume receipt of USDC for a skill sale is automatically a VDA transfer taxable at the VDA rate. Receipt as consideration and a later disposal or exchange are separate events requiring analysis under law in force for the tax year.
Ask the CA to confirm: business/professional income versus royalty/licence or other classification; INR valuation and recognition date; later USDC disposal/exchange treatment; TDS, foreign tax credit and foreign asset disclosures; return form, books and records.
GST: ask the CA who is the contractual recipient, whether the creator supplies a service/licence to Agensi or another party, place-of-supply and intermediary analysis, registration threshold/compulsory registration, whether LUT Form GST RFD-11 is available and required before zero-rated supplies without IGST, how USDC settlement meets current IGST/RBI payment rules, and invoice/self-billing reconciliation.
CBIC guidance says all statutory conditions must be met for export of services. GST Portal guidance says registered taxpayers using LUT for export/SEZ supplies without payment of IGST furnish Form GST RFD-11 before supply. These are not conclusions that this creator qualifies.

## 4. Intellectual property and third-party review
Current package scope: three ALFRED Skills instruction files; locally authored Markdown documentation and Python standard-library packaging/validation scripts; no declared third-party runtime dependency in the customer package; no model weights, binaries, credentials, API keys, private runtime, ALFRED Core code, user archives or external datasets. Synthetic fixtures are test-only and excluded from customer ZIPs.
Before submission: preserve authoring and commit history; review every copied phrase, sample, icon, logo, screenshot, dataset and code snippet for provenance/licence; do not imply third-party endorsement; confirm no contributor/employer/college agreement claims rights; clear ALFRED brand rights separately from copyright ownership.
The source files and package structure were reviewed in this release-candidate build, but this is not a complete independent legal opinion or trademark clearance.

### Trademark warning
A web search surfaced a third-party database report of an Indian pending application for the word mark ALFRED AI in Class 42, filed 8 October 2026. This is not an official Registry record and has not been independently verified. The official IP India public-search portal requires interactive verification and was not completed. A trademark professional should search exact, phonetic and similar marks in relevant classes and markets before commercial brand use. ALFRED is not cleared by this memo.

## 5. Security review status
The 0.2.0-rc.1 release candidate passed the local eight-point heuristic preflight on all four generated packages with no findings. Package metadata, unique skill names, file types, symlinks, paths, UTF-8 and archive integrity were also validated. Automated unit tests passed in GitHub Actions.
These are advisory local checks only. They cannot guarantee detection of every malicious pattern and do not replace Agensi's official scan or manual review. No official Agensi scan has been run.

## 6. Official references
- Agensi Terms: https://www.agensi.io/terms
- Agensi creator quickstart: https://www.agensi.io/docs/creator-quickstart
- Agensi earnings and payouts: https://www.agensi.io/docs/earnings-and-payouts
- Agensi security: https://www.agensi.io/docs/security
- Agensi protect your work: https://www.agensi.io/docs/protect-your-work
- CBIC sectoral FAQ: https://cbic-gst.gov.in/hindi/sectoral-faq.html
- GST Portal LUT guidance: https://tutorial.gst.gov.in/userguide/refund/Furnishing_of_Letter_of_Undertaking_for_Export_of_Goods_or_Services.htm
- Income Tax Department VDA TDS: https://wm.incometaxindia.gov.in/w/tds-on-payment-for-the-transfer-of-virtual-digital-assets-vdas-
- Income Tax Department ITR FAQ: https://www.incometax.gov.in/iec/foportal/help/FileITR-2Online-FAQ
- IP India trademark public search: https://tmrsearch.ipindia.gov.in/tmrpublicsearch/

## 7. Release decision
Do not accept paid orders until payout status is enabled, a CA confirms tax/GST treatment and records, trademark/IP counsel reviews ALFRED naming risk and third-party materials, intended host evaluations are completed, and Agensi's official scan and manual review pass.
