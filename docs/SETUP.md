# Setup guide

This is a **documentation preview**, not the runnable ALFRED distribution. The commands in section 1 prepare a local model environment independently of ALFRED. Section 2 records the existing private runtime's actual launch procedure; it requires source files that are not in this repository.

## 1. Prepare a local inference environment

The audited workstation uses Ubuntu 26.04.1 LTS, Python 3.14.4, Ollama 0.40.16, Qwen3:8B, a Ryzen 7 7445HS, 16 GB class system RAM and an RTX 4050 Laptop GPU with about 6 GB VRAM. Other Linux versions and hardware have not been systematically accepted. A GPU is useful for throughput; memory requirements vary by model and context.

1. Install Ollama using the [official Linux instructions](https://docs.ollama.com/linux).
2. If using NVIDIA acceleration, install a compatible driver and check it with `nvidia-smi`.
3. Ensure the local Ollama service is running, then download the tested model:

   ```bash
   ollama pull qwen3:8b
   ollama list
   ollama run qwen3:8b
   ```

4. Exit the model conversation with `/bye`. On a systemd installation, if the service is stopped, use `sudo systemctl start ollama`. The existing ALFRED configuration uses the loopback service at `127.0.0.1:11434`.

This is a standalone Ollama demonstration, not ALFRED. Initial installation and model acquisition require network access; inference with the downloaded model can run locally. The audited ALFRED runtime uses a 4,096-token configured context; Ollama's standalone defaults need not match it.

## 2. Existing ALFRED runtime launch (requires the source tree)

On the development workstation, after obtaining the source and its compatible project-local environment, the verified entry points are:

```bash
cd ~/ALFRED
.venv/bin/python -B alfred_gui.py
```

Terminal alternative:

```bash
cd ~/ALFRED
.venv/bin/python -B alfred.py
```

The existing source tree has a pinned desktop dependency manifest, a separate browser dependency manifest and a Python virtual environment. The source and manifests are not part of this preview, so a fresh installation of the full system cannot yet be reproduced from this repository. Do not create empty entry-point files or run these launch commands against this documentation clone.

Once a runnable subset is reviewed and released, setup documentation will include its exact dependency manifests, environment creation, browser installation where applicable, supported platforms, smoke tests and known limitations.

## 3. Review the public documentation

```bash
git clone https://github.com/Albin-cleatus/ALFRED.git
cd ALFRED
python3 scripts/check_docs.py
python3 -m unittest discover -s scripts -v
```

Use Python 3.12 or later for the documentation checks. Read the README, benchmark notes and roadmap. No Codex subscription is needed for normal local inference. Development tooling is a separate concern.

## 4. Safety and diagnostics

Use synthetic tasks and explicit workspace approvals. Leave memory disabled unless storage is intended. Never expose the Ollama loopback service to untrusted networks without reviewing authentication and access controls. For a running local model, `ollama ps` shows loaded models; `nvidia-smi` shows device-wide NVIDIA telemetry.

Full installation and release instructions are pending source, dependency and license review.
