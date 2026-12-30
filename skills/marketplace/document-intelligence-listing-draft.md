# Agensi standalone listing draft — Document Intelligence

**Status:** Draft for owner review. Not submitted or approved. Confirm current dashboard field limits and listing-name availability before submission.

## Listing name
ALFRED Document Intelligence

## Summary
A source-grounded document workflow for extracting, comparing and reporting information from user-provided documents.

## Functions
- **Extract** requested facts, dates, figures and source locations from supplied documents.
- **Compare** multiple documents and preserve material differences and contradictions.
- **Trace** findings to page, section, table or another available source locator.
- **Validate** calculations, units, dates and table relationships against the inspected source.
- **Report** missing, ambiguous, unreadable or unsupported information without filling gaps by guesswork.

## Description
ALFRED Document Intelligence guides a compatible AI agent through a structured workflow for analysing documents supplied or authorised by the user. It builds an evidence ledger, separates explicit statements from calculations and interpretation, checks completeness, and produces a requested summary, extraction table or report.

It is an instruction package, not an OCR engine, document parser, hosted service or AI model. Results depend on the host's file-reading and document-inspection capabilities. Scanned, encrypted, corrupt or partially extracted documents may require additional tools or manual review.

## Requirements and compatibility
Requires an agent host that supports the SKILL.md format and can access the documents authorised by the user. Compatibility with individual host products and versions must be tested before being claimed.

## See it in action
Ask: "Compare the deadlines and eligibility criteria in these two supplied policy PDFs. Cite the page or section for each finding, preserve contradictions, and mark any missing detail as Not stated."

Expected behaviour: a comparison table with source locations, differences and unresolved questions. The result should not infer which policy supersedes the other unless the documents establish that.

## Limitations
Does not guarantee OCR accuracy, legal interpretation, complete extraction or correctness. Does not execute document macros or scripts, and does not transmit document content to external services without explicit approval.
