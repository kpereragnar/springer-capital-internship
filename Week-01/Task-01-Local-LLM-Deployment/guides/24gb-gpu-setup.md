# Getting Started: Local LLM on a 24 GB GPU Workstation

## 1. Target hardware

This guide assumes:
- Linux x86-64.
- One NVIDIA consumer GPU with 24 GB VRAM (for example, RTX 3090 or RTX 4090 class).
- 64 GB system RAM recommended; 32 GB may work for smaller models.
- Current compatible NVIDIA driver.
- Adequate SSD capacity and cooling.

A GPU advertised as 24 GB may expose a slightly different usable amount to the runtime. Do not assume all 24 GB are available to model weights.

## 2. Verify the GPU and driver

```bash
nvidia-smi
```

Record:
- GPU name and VRAM.
- Driver version.
- CUDA compatibility shown by the driver.
- Idle VRAM usage.

If `nvidia-smi` is unavailable or reports an error, resolve the driver installation before attempting GPU inference.

## 3. Choose a model size

Recommended first choices:
- 7B/8B Q4_K_M or Q5_K_M for fast interactive testing.
- 14B Q4_K_M/Q5_K_M for a larger model with room for context and runtime buffers.
- 14B Q8_0 only after checking actual file size and available VRAM.
- 32B Q4_K_M is a boundary case on 24 GB: the file can consume most of VRAM before cache and runtime allocations. Use a smaller context or partial CPU offload if necessary.
- 70B models cannot be fully loaded into 24 GB VRAM at common 4-bit quantizations.

## 4. Option A — Ollama

Install using the official Linux instructions: https://ollama.com/download/linux

Verify GPU visibility:

```bash
nvidia-smi
ollama --version
```

Run a model:

```bash
ollama run qwen2.5:14b
```

Model tags change; confirm the exact tag and quantization in the official library. While generating, inspect GPU utilisation:

```bash
watch -n 1 nvidia-smi
```

Ollama may use CPU and GPU layers depending on model and available memory. Confirm actual placement and memory usage rather than assuming full GPU residency.

## 5. Option B — llama.cpp with CUDA

Install build prerequisites:

```bash
sudo apt update
sudo apt install -y git cmake build-essential
```

Clone and build with CUDA (requires a compatible NVIDIA driver and CUDA toolkit):

```bash
git clone https://github.com/ggml-org/llama.cpp.git
cd llama.cpp

cmake -B build   -DGGML_CUDA=ON   -DCMAKE_BUILD_TYPE=Release

cmake --build build --config Release -j"$(nproc)"
```

If CMake cannot find the CUDA toolkit, check the installed toolkit and compiler paths against the current llama.cpp build documentation.

Run a GGUF model:

```bash
./build/bin/llama-server   -m "$HOME/Models/gguf/model-Q4_K_M.gguf"   -ngl 99   -c 4096   --host 127.0.0.1   --port 8080
```

If VRAM allocation fails:
1. Lower `-c` (context size).
2. Reduce the number of GPU layers (`-ngl`).
3. Close other GPU applications.
4. Use a smaller quantization or model.
5. Consider partial CPU offload, understanding that it may reduce speed.

Check health:

```bash
curl http://127.0.0.1:8080/health
```

## 6. Option C — LM Studio

1. Install the supported Linux version from https://lmstudio.ai/.
2. Download a GGUF model whose exact file size leaves room for context and runtime overhead.
3. Load the model and enable GPU offload.
4. Start with a 4K context.
5. Monitor GPU memory with `nvidia-smi`.
6. Start the local API server from the Developer tab or `lms server start`.

LM Studio's GPU layer and memory settings can help tune the balance between VRAM and system RAM. Verify the model is actually using the GPU.

## 7. Option D — vLLM

vLLM is appropriate when the objective is to serve requests with batching and concurrency, rather than simply chat with one model locally.

Before installing:
- Confirm the GPU compute capability is supported by the current vLLM release.
- Confirm Linux, Python, CUDA, and driver compatibility from the official installation matrix.
- Use a clean virtual environment or the official container image to avoid dependency conflicts.
- Confirm the chosen model architecture and quantization are supported by the installed version.

A typical serving command after installation is:

```bash
vllm serve <model-id>   --host 127.0.0.1   --port 8000
```

Check the current official documentation for the exact installation method and supported model/quantization combinations. Do not reuse a CUDA installation command from an older vLLM release without checking compatibility.

## 8. Basic API check

For a vLLM server configured with an OpenAI-compatible API, a request commonly follows this pattern (replace model name with the served model identifier):

```bash
curl http://127.0.0.1:8000/v1/chat/completions   -H 'Content-Type: application/json'   -d '{
    "model": "<served-model-name>",
    "messages": [
      {"role": "user", "content": "Explain GPU memory budgeting briefly."}
    ],
    "max_tokens": 128
  }'
```

Use the exact model name returned by the server or configured in its launch options.

## 9. Benchmark and monitor

During each run:

```bash
watch -n 1 nvidia-smi
```

Record peak VRAM, GPU utilisation, model load time, time to first token, prompt processing speed, decode tok/s, context length, and concurrency.

Run the same benchmark prompt and settings across runtimes. A single interactive response is not a robust benchmark.

## 10. Network and security

Keep the server on loopback (`127.0.0.1`) for local testing. If LAN access is required, configure a firewall, authentication, and a trusted network boundary. Never expose an unauthenticated model server to the public internet.
