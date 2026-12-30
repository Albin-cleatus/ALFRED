# Agensi standalone listing draft — Code Intelligence

**Status:** Draft for owner review. Not submitted or approved. Confirm current dashboard field limits and listing-name availability before submission.

## Listing name
ALFRED Code Intelligence

## Summary
A repository-analysis workflow for understanding codebases, tracing behaviour and preparing evidence-based reviews and change plans.

## Functions
- **Map** repository structure, entry points, manifests, tests and CI workflows.
- **Trace** relevant execution paths through configuration, data flow and side effects.
- **Investigate** bugs using supplied reproduction steps, tests and source evidence.
- **Review** security-sensitive code paths and compare implementation with documentation claims.
- **Plan** minimal, testable changes with acceptance criteria, validation steps and rollback considerations.

## Description
ALFRED Code Intelligence guides a compatible AI agent through repository orientation, implementation tracing, bug investigation and structured code review. It distinguishes observed code from documentation claims, records revision and path evidence, and reports what was and was not inspected.

It is an instruction package, not a static-analysis engine, vulnerability scanner, compiler, hosted code-review service or AI model. Actual repository access, command execution and test results depend on the host's available tools and user permissions.

## Requirements and compatibility
Requires an agent host that supports the SKILL.md format and authorised access to the repository. Runtime tests require an appropriate execution environment and explicit permission. Compatibility with individual host products and versions must be tested before being claimed.

## See it in action
Ask: "Inspect this repository at the current commit. Compare the README's archive-safety claim with the implementation, identify the relevant code paths, and propose a minimal regression test. Do not modify files."

Expected behaviour: a finding with repository revision, source paths, observed evidence, impact, reproduction status, remediation and a regression-test proposal. It must not claim that code was executed unless it was.

## Limitations
Does not guarantee a complete security audit, bug reproduction, test execution or vulnerability detection. It must not execute unknown scripts, install dependencies or make repository changes without appropriate authorisation.
