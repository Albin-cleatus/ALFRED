# Changelog

## 0.2.0-rc.1 — Release candidate

- Reworked package metadata to identify the release candidate explicitly.
- Replaced development-preview package naming with release-candidate naming.
- Normalised ZIP metadata and archive ordering for repeatable builds.
- Strengthened package validation for frontmatter, unique skill names, paths, file types, symlinks and archive integrity.
- Updated release documentation to distinguish local validation from Agensi approval.
- Retained explicit external host, IP, creator verification, payout and tax release gates.

## 0.1.0 — Initial scaffold

- Created three separate portable skill concepts.
- Added security, contribution and acceptance-test guidance.
- Added an Agensi listing draft.
- Excluded ALFRED Core code, dependencies, model weights and private state.

## 0.2.0-rc.1 remediation branch (unreleased)

- Tightened YAML frontmatter validation and canonical package paths.
- Added standalone root-level `SKILL.md` enforcement and archive decompression limits.
- Hardened ZIP scanning for unsafe paths, encrypted members and corrupt archives.
- Added regression coverage for malformed frontmatter, symlinks, path traversal and archive structure.
- Corrected release documentation line breaks and clarified that host compatibility and marketplace approval remain unverified.
