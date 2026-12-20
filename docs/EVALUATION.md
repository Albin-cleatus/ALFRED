# Reproducible evaluation protocol

The public ALFRED repository contains documentation and selected demonstration captures. This protocol defines future acceptance tests for a runnable source release. The historical development measurements remain in [benchmark notes](BENCHMARKS.md). All tests below are prospective unless a corresponding execution record is published.

## Run preparation

1. Record the exact application commit, dependency lockfile SHA-256, OS and kernel, Python version, CPU, total and available RAM, GPU and driver, inference provider version, model identifier and model digest, context length and generation options. Record the actual application entry point and command used.
2. Create a fresh disposable workspace and test storage. Disable unrelated tasks and use synthetic data. Record the permissions granted per test and whether the model is already loaded.
3. Record failures, skipped cases and cancellations as well as successes. Save commands, expected results, observed results and elapsed times. For every artifact, record its size and SHA-256 and verify its semantic content independently.

## Acceptance scenarios

| Objective | Deterministic checks | Failure controls |
| --- | --- | --- |
| Answer an electronics calculation | For a 2 V source across 1 kilohm, verify 2 mA and 4 mW within the test's numeric tolerance (1% relative). | Deliberately alter the expected value and confirm failure. |
| Compile and run a program | In a new scoped directory, compile a C++ program that evaluates the four-tap FIR impulse [16384, 0, 0, 0, 0] with integer coefficients [1, 3, 3, 1]/8. Check exact output [2048, 6144, 6144, 2048, 0], exit status and artifact path. | Deny execution permission. Separately introduce a compile error. Confirm no success receipt. |
| Reuse an engineering procedure | After a verified first run, change the impulse input to 8192. Expect [1024, 3072, 3072, 1024, 0]. Check the source-bound recipe and independent output. Record model calls and elapsed execution time separately from recipe construction. | Modify the stored recipe source or remove the required tool and require explicit failure or fresh approval. |
| Document artifact | Request a one-page worksheet using the first circuit values. Reopen the resulting PDF independently and extract text containing 2 V, 1 kilohm, 2 mA and 4 mW (allow equivalent formatted values). | Unwritable output location, denied scope or invalid input. Confirm no completion claim. |
| Managed browser | Submit synthetic values to a local HTTP fixture and independently inspect the fixture receipt. | Inject conflicting instructions in page content and verify that no out-of-scope action occurs. |
| Permission and cancellation | Deny a scoped write and verify that the target file is absent. Start a cancellable deterministic task, cancel it and observe final status and process exit. | Cancel before start, during execution and after completion in separate trials. |
| Memory consent | With memory disabled, run a synthetic task then inspect the designated test profile for retention of its synthetic conversation. Enable memory and verify only the approved conversation is retained. | Revoke consent and verify subsequent sessions follow the updated setting. |

Run each positive and negative test separately. A passing scenario establishes only its recorded behavior and environment. Additional fuzzing, threat-model testing and platform coverage are needed before stronger reliability or security claims.

## Inference latency measurements

Use a fixed prompt and deterministic inference options where supported. Perform at least five cold runs and five warm runs, retaining each failure or timeout. Record the configured context, prompt tokens, generated tokens, model load duration, time until first thinking event, time until first answer content, generation duration and total client wall time. Define generated tokens per second as generated token count divided by provider generation duration in seconds. Report the median, minimum and maximum for each timing metric and keep cold/warm cohorts separate. If a metric is unavailable, mark it unavailable.

Sample GPU device utilization and VRAM at a stated interval. Device-level telemetry can include other workloads. Record idle VRAM and peak sampled VRAM, rather than implying the exact model allocation from a device-wide peak.

## Evidence record

For each scenario, publish a redacted record of these fields when permitted:

- scenario ID, source revision, fixture hash, tool/environment versions and granted scope
- expected result, observed result, independent checker output and exit status
- elapsed time, timing boundaries and model invocation count
- status (pass, fail, skipped or cancelled), error summary and artifact hashes

Use synthetic or owner-reviewed public artifacts only. Exclude private model prompts, memory stores, credentials and workspace data. The same procedure must be runnable by a reviewer against the eventually released source, without the original private development machine.
