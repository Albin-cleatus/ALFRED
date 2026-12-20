# Engineering evidence

## Publication audit — 15 December 2026

The local audit used disposable project state, synthetic prompts and isolated fixtures. These are reported measurements from the supplied development records, not independently reproduced on another machine.

| Check | Recorded outcome |
| --- | --- |
| Unittest discovery | 417/417 passed in 17.452 s |
| GUI streaming | Committed response, 36.035 s client wall time |
| CLI exchange | 21.2 generated tokens/s; 10.31 s provider total |
| Managed Firefox | 5/5 in 2.760 s; loopback fixture, zero model calls |
| Contained execution | 6/6; initial program took 0.127 s |
| PDF generation | One page, 22,742 bytes; reopened and independently extracted |
| Procedural reuse | 8/8 in 0.980 s; zero new model calls; compiled native output verified as 43 |

### Inference details

Qwen3:8B, 4,096-token configured context; 907 prompt tokens, 234 generated tokens. GUI inference generated 21.13 tokens/s. Time to first thinking event was 25.208 s; time to first answer content was 34.518 s. Ollama total was 35.97 s, including 23.479 s of model loading. Generation itself took 11.076 s.

Peak sampled NVIDIA utilization was 95%; device-wide memory went from 12 MiB to 4,708 MiB of 6,141 MiB. The separate active-GPU screenshot records 79% and 4,710 MiB in a different run, which did not retain a terminal answer.

The owner's subsequent GUI demonstrations displayed 21.3 tokens/s for a technical response and 20.2 tokens/s for a FIR calculation. These are UI readings rather than independent controlled benchmarks.

### Important boundaries

- The 417-test run includes unit, integration, deterministic and isolated host checks; passing does not establish whole-system acceptance.
- The C++ reuse trial executed a previously validated model-origin recipe on new input, after initial GUI and fixture setup. It does not establish general autonomous learning.
- The managed-browser fixture was local, not evidence of reliable public web tasks.
- The initial audit staging copy was incomplete; the corrected copy passed. Initial GUI capture and browser harness attempts also failed before corrected runs.
- Historical public-browser tasks include successes, cancelled tasks, failed research-answer delivery and a failed video-playback objective.
- The fresh checksum response contained overstatements. The later FIR chat response calculated a correct numerical sum but did not demonstrate actual compilation or file delivery, and its reasoning duration was 447.8 seconds.

These cases inform the current focus on task routing, verified artifacts, latency and recovery.

[Evaluation protocol](EVALUATION.md) defines the data and checks needed to independently reproduce these results after a runnable source release.

[Return to project overview](../README.md)
