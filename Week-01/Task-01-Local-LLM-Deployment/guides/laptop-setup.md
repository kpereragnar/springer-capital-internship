# Getting Started: Local LLM on a Laptop

This guide provides a conservative Linux/Kali-oriented setup. The commands assume an x86-64 Linux laptop. Check the vendor's current installation instructions before using them on a different distribution or architecture.

## 1. Check the laptop

```bash
uname -a
lscpu
free -h
lsblk
```

If an NVIDIA GPU is present:

```bash
nvidia-smi
```

Record CPU model, RAM, free disk space, GPU model, and VRAM. Keep at least 15–25 GB of free disk space for a first model experiment; larger models need substantially more.

## 2. Recommended starting configuration

| System memory | Suggested first model |
|---|---|
| 8 GB | 1B–3B, low context; expect constraints |
| 16 GB | 3B–8B Q4, moderate context |
| 32 GB | 7B–14B Q4/Q5, depending on CPU and workload |

For a first run, choose a 3B or 7B instruction-tuned model in a 4-bit quantization. Begin with a 2K–4K context.

## 3. Option A — Ollama

Install using the official Linux installation instructions at https://ollama.com/download/linux.

After installation, verify:

```bash
ollama --version
systemctl status ollama --no-pager
```

Run a small model (example tag; confirm availability and current model naming in the Ollama library):

```bash
ollama run llama3.2:3b
```

Inside the prompt, test with a simple instruction:

```text
Explain the difference between RAM and VRAM in five bullet points.
```

In another terminal, inspect the local API:

```bash
curl http://localhost:11434/api/tags
```

A simple generation request:

```bash
curl http://localhost:11434/api/generate   -H 'Content-Type: application/json'   -d '{"model":"llama3.2:3b","prompt":"Explain CPU inference in two sentences.","stream":false}'
```

Stop the interactive session with `Ctrl+D` or `Ctrl+C`.

## 4. Option B — llama.cpp

Install build prerequisites (package names may differ by distribution):

```bash
sudo apt update
sudo apt install -y git cmake build-essential
```

Clone and build the CPU version:

```bash
git clone https://github.com/ggml-org/llama.cpp.git
cd llama.cpp
cmake -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release -j"$(nproc)"
```

Download a compatible GGUF model from a trusted model publisher. Check the model card, licence, architecture support, and exact quantization. Store large model files outside the Git repository, for example:

```bash
mkdir -p "$HOME/Models/gguf"
```

Run a prompt (replace the path with the actual file):

```bash
./build/bin/llama-cli   -m "$HOME/Models/gguf/model-Q4_K_M.gguf"   -c 4096   -p "Explain local LLM inference."
```

Start a local server:

```bash
./build/bin/llama-server   -m "$HOME/Models/gguf/model-Q4_K_M.gguf"   -c 4096   --host 127.0.0.1   --port 8080
```

Check server health:

```bash
curl http://127.0.0.1:8080/health
```

Use `--help` to inspect flags for the exact build. GPU acceleration requires building with the correct backend (for example, CUDA for supported NVIDIA hardware); do not assume a CPU build will use the GPU automatically.

## 5. Option C — LM Studio

1. Open the official LM Studio download page: https://lmstudio.ai/
2. Download the Linux build supported by the laptop's architecture and distribution.
3. Install/run the AppImage according to the current vendor instructions.
4. Search for a small instruction model and select a quantization that fits available memory.
5. Load it with a modest context size.
6. Test several prompts and observe memory use.
7. For API access, open the Developer tab and start the local server, or use:

```bash
lms server start
```

The API can be used locally; consult the current API documentation for the exact endpoint and authentication configuration.

## 6. Benchmark a first run

Use a fixed prompt and output length. Record:
- Model and quantization.
- Context size.
- Runtime and version.
- Time to first token.
- Decode tokens per second.
- Peak system RAM and GPU VRAM.
- Whether the laptop throttled due to heat or power limits.

Do not compare results from different prompts, context lengths, or output lengths as if they were equivalent.

## 7. Laptop security

- Keep the API bound to `127.0.0.1` unless LAN access is required.
- Do not expose the local API directly to the internet.
- Avoid placing confidential documents in third-party model repositories or online benchmark services.
- Keep model weights outside source control.
- Check model licence terms before business use.
