<div align="center">

# A L F R E D

**Your local intelligence.**

An experimental local-first AI operating assistant for engineering and computer tasks.

![Status](https://img.shields.io/badge/status-research%20prototype-253d33)
![Runtime](https://img.shields.io/badge/runtime-Ollama-253d33)
![Platform](https://img.shields.io/badge/platform-Ubuntu-253d33)
![Model](https://img.shields.io/badge/model-Qwen3%3A8B-253d33)
[![Documentation checks](https://github.com/Albin-cleatus/ALFRED/actions/workflows/docs.yml/badge.svg?branch=main)](https://github.com/Albin-cleatus/ALFRED/actions/workflows/docs.yml)

[First look](#first-look) · [Architecture](#architecture) · [Engineering evidence](#engineering-evidence) · [Setup](docs/SETUP.md) · [Roadmap](docs/ROADMAP.md) · [Documentation license](LICENSE)

</div>

> **Work in progress — documentation preview.** This repository introduces ALFRED and its measured development milestones. The complete runnable application, model weights and private project state are not distributed here yet.

## First look

ALFRED began as a personal experiment with running language models locally. The goal has grown into an assistant that can understand an objective, carry out authorized computer operations, check the result and reuse validated procedures.

Rather than treating a generated answer as proof of success, the project separates model proposals, user consent, execution and verification. I am building it iteratively on consumer hardware, recording what works and what still needs improvement.

![ALFRED native desktop interface](screenshots/01-desktop.png)

*Actual ALFRED desktop interface running locally on Ubuntu, captured 15 December 2026.*

| Native application launch | Verified procedural reuse |
| --- | --- |
| ![Calculator launch](screenshots/03-application-launch.png) | ![C++ procedure reuse](screenshots/04-procedural-reuse.png) |

**[View all nine application screenshots and capture notes](screenshots/README.md)**

## Current development

| Area | Current scope |
| --- | --- |
| Local inference | Streaming Qwen3:8B through Ollama; 4,096-token configured context |
| Interfaces | Native Qt desktop and Python CLI |
| Memory | Opt-in SQLite conversation storage and project-scoped document retrieval |
| Computer interaction | Approved installed-application launch; managed Firefox browser |
| Engineering execution | Contained C/C++ compilation, execution and file generation |
| Procedural reuse | Source-bound, tested recipes with bounded deterministic reuse |
| Reliability | Task journaling, cancellation, permission boundaries and explicit failure reporting |

These are implemented components and scoped demonstrations, not blanket claims of autonomous task completion.

## Architecture

```mermaid
flowchart TD
    U["User objective"] --> UI["Qt desktop / CLI"]
    UI --> P["Planning and scope review"]
    M["Ollama / Qwen3:8B"] <--> P
    P --> G["Permission gate"]
    G --> B["Managed browser"]
    G --> C["Contained execution"]
    G --> D["Document tools"]
    G --> A["Application launch"]
    B --> V["Outcome checks"]
    C --> V
    D --> V
    A --> V
    V --> J["Task journal / result"]
    J -. "Opt-in, tested recipes" .-> R["Procedural memory"]
    R -. "Validated reuse" .-> P
```

[Detailed runtime architecture diagram](screenshots/02_Runtime_Architecture.png) shows sessions, local stores, authority checks, inference and execution boundaries. This is a high-level view of the experimental architecture. Individual paths have different verification coverage. Native application launch, for example, is not unrestricted desktop control.

## Engineering evidence

**Publication audit: 15 December 2026.** Measurements were collected on a disposable local staging copy using synthetic data and scoped fixtures.

| Measurement | Recorded result |
| --- | ---: |
| Regression suite | 417/417 passing (17.452 s) |
| Local GUI inference | 21.13 tokens/s |
| Local CLI inference | 21.2 tokens/s |
| Peak sampled GPU utilization | 95% |
| Peak sampled device VRAM | 4,708 MiB |
| Contained execution | 6/6 checks |
| Managed-browser loopback fixture | 5/5 checks |
| Procedural reuse | 8/8 checks in 0.980 s; zero new LLM calls |
| Native PDF artifact | Generated, reopened and independently extracted |

The procedure trial reused a previously tested model-origin C++ recipe. Its measured time excludes initial GUI and fixture setup; it does not measure arbitrary reasoning speed. Test counts do not establish overall autonomy.

See [benchmark notes](docs/BENCHMARKS.md) for timing boundaries, retained failures and the [repeatable evaluation protocol](docs/EVALUATION.md) for a future runnable release.

## Development environment

| Component | Audited configuration |
| --- | --- |
| OS | Ubuntu 26.04.1 LTS |
| CPU | AMD Ryzen 7 7445HS |
| GPU | NVIDIA GeForce RTX 4050 Laptop GPU (6 GB class VRAM) |
| RAM | 16 GB class; approximately 14.35 GiB visible |
| Python | 3.14.4 |
| Inference | Ollama 0.40.16 / Qwen3:8B |

This is a measured development configuration, not an independently established minimum hardware specification.

## Setup

The [setup guide](docs/SETUP.md) explains how to prepare an Ubuntu machine for local Ollama inference and records the launch commands used with the existing ALFRED source tree.

The current public repository is documentation-only. Cloning it will **not** install the complete application. A runnable source release will require separate dependency, security and licensing review.

## Roadmap

The current priority is better end-to-end reliability: route goals to the correct execution tools, verify saved outputs, reduce unnecessary latency and preserve recoverable task state. Longer-term goals include wider application control, voice and vision, scientific and CAD workflows and more robust procedural learning.

See [development roadmap](docs/ROADMAP.md) for the distinction between current capabilities and research goals.

## Project ownership

Project direction, technical requirements, acceptance criteria and engineering decisions: **Albin Cleatus**. Codex has assisted with research, architecture, implementation, debugging, testing and documentation. Ollama, Qwen3, Qt, Playwright and upstream Hermes components retain their respective provenance and licenses.

## Documentation verification

```bash
python scripts/check_docs.py
python -m unittest discover -s scripts -v
```

These commands check local documentation links, image paths and Markdown section anchors, plus the checker's regression tests. The public application source is pending review, so runtime verification is outside the documentation CI.

## Contributing

Documentation corrections, reproducible evaluation ideas and scoped acceptance criteria are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution and evidence standards.

## Security and licensing

Local inference does not imply absolute privacy or security. Memory is opt-in, browser tasks can access the network when authorized, and native applications retain normal operating-system permissions. See [security and publication boundaries](docs/SECURITY.md). The original authored documentation is licensed under the [MIT License](LICENSE), subject to the [scope and third-party notice](NOTICE.md). No application source license is granted by this documentation preview.

---

**A first look, not a finished product.** Development remains iterative and experimental.
