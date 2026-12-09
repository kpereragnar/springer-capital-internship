# Local LLM Deployment: Framework Comparison and Hardware Sizing

**Prepared for:** Springer Capital  
**Assignment:** Week 01 — Task 01  
**Status:** Research draft  
**Last reviewed:** 9 December 2026

## Executive summary

Running a large language model (LLM) locally is practical on both laptops and desktop workstations, but the right runtime depends on the intended use. Ollama is a straightforward model manager and local API; llama.cpp provides fine-grained control and broad CPU/GPU portability through GGUF; LM Studio offers a desktop-oriented graphical workflow and local API; and vLLM is designed for high-throughput model serving, especially on supported accelerators.

For a laptop, begin with a compact 3B–8B model in a 4-bit quantization, modest context length, and CPU or partial GPU offload. For a single 24 GB consumer GPU, 7B–14B models are comfortable starting points; some 30B–32B 4-bit models may be partially or fully loadable depending on actual file size, context length, KV-cache precision, and runtime overhead. A 70B model at 4-bit does not fit entirely in 24 GB VRAM and requires system-RAM offload or multiple GPUs.

The headline conclusion is that model-file size is only the starting point for capacity planning. Runtime buffers, the key-value (KV) cache, context length, batch size, concurrent requests, and operating-system overhead must also be budgeted.

## 1. Scope and evaluation method

This report compares:

- **Ollama:** local model acquisition, execution, and API access.
- **llama.cpp:** efficient inference using GGUF, CPU kernels, GPU backends, and hybrid CPU/GPU offload.
- **LM Studio:** desktop application for downloading, loading, chatting with, and serving local models.
- **vLLM:** inference and serving engine focused on throughput, batching, and accelerator utilisation.

The report covers single-machine CPU and consumer-GPU use. It does not claim that every runtime supports every GPU, model architecture, quantization format, or operating system. Compatibility must be checked against the exact release and backend.

### Evaluation criteria

1. Installation and operational complexity.
2. CPU-only viability.
3. GPU acceleration and supported backends.
4. Quantized model formats.
5. Local API and integration options.
6. Memory efficiency and context handling.
7. Suitability for interactive desktop use versus concurrent serving.

## 2. Framework comparison

| Framework | Primary role | CPU mode | Consumer-GPU mode | Interface | Best fit |
|---|---|---|---|---|---|
| Ollama | Model manager and local inference service | Yes, subject to model and CPU capability | NVIDIA and supported AMD/other configurations; verify current matrix | CLI, REST API, integrations | Fast setup, local development, simple API |
| llama.cpp | Portable inference engine | Strong CPU support and CPU optimisations | CUDA, Metal, Vulkan, HIP and other backends depending on build | CLI and `llama-server` HTTP API | GGUF, CPU inference, hybrid offload, tuning |
| LM Studio | Desktop model client and local server | Yes, subject to OS and model | GPU offload supported on compatible hardware | GUI, CLI, REST and OpenAI-compatible API | Desktop experimentation and non-specialist workflows |
| vLLM | High-throughput model serving engine | CPU backend exists but is not its main strength; performance and feature support vary | Strongest on supported NVIDIA data-centre/consumer GPUs; AMD and Intel support is release-dependent | Python, CLI, OpenAI-compatible server | Concurrent requests, batching, service deployment |

### 2.1 Ollama

Ollama packages model acquisition and execution behind a simple command-line workflow and local service. A typical first run is:

```bash
ollama run llama3.2:3b
```

Its local API is useful for applications that need a local model endpoint. Ollama is usually the quickest starting point for an individual developer who wants to test models without manually managing GGUF files or compiling an inference engine.

**Strengths**
- Simple model pull/run workflow.
- Local service and API integration.
- Handles model packaging and runtime configuration.
- Supports CPU and supported GPU acceleration.

**Limitations**
- Less low-level control than llama.cpp.
- Exact GPU support depends on drivers, hardware generation, and the current Ollama release.
- Model tags and packaging may abstract away the underlying quantization details; inspect the model manifest or documentation when exact quantisation matters.

**Use when:** ease of installation and a local API matter more than low-level tuning.

### 2.2 llama.cpp and GGUF

llama.cpp is a C/C++ inference project designed to run models across a broad range of hardware. It supports CPU inference and multiple accelerator backends. Its GGUF format stores model tensors and metadata in a format designed for efficient loading and inference.

A common workflow is to download a compatible GGUF file and run:

```bash
./build/bin/llama-cli -m ./models/model-Q4_K_M.gguf -p "Explain local inference."
```

For an HTTP service:

```bash
./build/bin/llama-server   -m ./models/model-Q4_K_M.gguf   -c 4096   --host 127.0.0.1   --port 8080
```

For NVIDIA GPU offload, a CUDA-enabled build can use a command such as:

```bash
./build/bin/llama-server   -m ./models/model-Q4_K_M.gguf   -ngl 99   -c 4096   --host 127.0.0.1   --port 8080
```

`-ngl 99` requests a high number of GPU layers; it does not guarantee that the entire model fits. Reduce the value if VRAM is insufficient. The precise flags can vary by release; verify with `llama-server --help`.

**Strengths**
- Broad CPU support and multiple GPU backends.
- Fine-grained control over context, GPU layers, threads, and batching.
- GGUF ecosystem offers many quantization choices.
- Hybrid CPU/GPU inference can run models larger than VRAM.

**Limitations**
- More manual setup and tuning than Ollama or LM Studio.
- GGUF compatibility depends on architecture support and model conversion quality.
- CPU offload can make a large model technically runnable but too slow for a good interactive experience.

**Use when:** portability, GGUF quantization, CPU inference, and detailed control are priorities.

### 2.3 LM Studio

LM Studio provides a desktop interface for discovering, downloading, loading, and chatting with local models. It can also expose a local API, including OpenAI-compatible endpoints, for applications and scripts.

Typical workflow:
1. Install the Linux AppImage or supported desktop package.
2. Search for a model compatible with the available RAM/VRAM.
3. Download a suitable quantization.
4. Load the model and configure context and GPU offload.
5. Start the local server from the Developer tab or CLI.
6. Connect an application to the local endpoint.

Example CLI command to start the server:

```bash
lms server start
```

**Strengths**
- Accessible GUI for model discovery and experimentation.
- Model loading and GPU offload controls.
- Local API server and common API compatibility options.
- Can work offline after model files are downloaded.

**Limitations**
- Desktop-oriented; less suitable for unattended server operation than a dedicated serving engine.
- Supported operating systems and hardware requirements change; check the current requirements page.
- Performance still depends on model, context, hardware, and backend.

**Use when:** a graphical workflow and quick local experimentation are important.

### 2.4 vLLM

vLLM is an inference and serving engine designed for efficient model serving and high throughput. Its core advantages include continuous batching, memory management, and optimisations for concurrent requests. It is especially relevant when a local machine is expected to serve multiple clients rather than one interactive user.

A typical NVIDIA setup uses a supported Linux environment and a compatible CUDA build. A common launch pattern is:

```bash
vllm serve <model-id>   --host 127.0.0.1   --port 8000
```

The exact installation command and supported Python/CUDA versions must be taken from the current vLLM installation documentation. Do not assume that a command for one CUDA release works with another.

**Strengths**
- Designed for throughput and concurrent inference.
- OpenAI-compatible serving interface.
- Strong ecosystem for supported accelerator platforms.
- Quantization support for selected formats and hardware combinations.

**Limitations**
- More complex installation and dependency management.
- Linux is the primary supported environment; native Windows support is not provided.
- CPU execution is possible in selected configurations but is not its main performance target.
- Quantization formats and kernels are hardware-specific; GGUF is not a drop-in replacement for llama.cpp's native workflow.

**Use when:** serving multiple requests or building a local inference service where throughput matters.

## 3. GGUF quantization levels

Quantization reduces the numerical precision used to store model weights. Lower precision generally reduces file size and memory use, but can affect model quality and sometimes speed. The exact size depends on architecture, tensor types, metadata, and mixed-precision tensors.

| Quantization | Approx. effective bits/weight | Typical trade-off | Practical view |
|---|---:|---|---|
| Q2 / IQ2 | ~2–3 | Very small; greater quality degradation risk | Only when memory is severely constrained; evaluate carefully |
| Q3_K_M | ~4.0 | Smaller than Q4; more quality loss | Useful for constrained systems, but not default choice |
| Q4_K_M | ~4.9 | Strong size/quality balance | Recommended starting point for many GGUF deployments |
| Q5_K_M | ~5.7 | Larger, often better fidelity than Q4 | Good when extra memory is available |
| Q6_K | ~6.6 | Higher fidelity, larger file | Useful when quality is prioritised |
| Q8_0 | ~8.5 | Near high-precision behaviour for many uses, but much larger | Use when memory allows and quality matters |
| F16 / BF16 | 16 | High precision, large memory footprint | Often impractical on consumer hardware for larger models |

The `K_M` suffix identifies a mixed K-quant strategy; it is not simply a claim that every tensor is stored at exactly four or five bits. Quantization quality varies by model and task. Compare outputs on representative prompts rather than assuming one quant is universally best.

## 4. Hardware sizing principles

A first-order estimate for weight storage is:

`parameter_count × effective_bits_per_weight ÷ 8`

This estimates weight bytes only. Actual runtime memory also includes:
- KV cache, which grows with context length, layer count, attention configuration, and concurrent sequences.
- Runtime and compute buffers.
- Temporary memory used during prompt processing.
- Operating-system and other application usage.

For full GPU residency, model weights plus cache and runtime overhead must fit in VRAM. For CPU inference, the weights and runtime memory must fit in system RAM. A model can run with partial GPU offload, but it will not perform like a fully GPU-resident model.

## 5. Recommendations

### Laptop
- Start with 3B–8B at Q4_K_M.
- 16 GB system RAM is a practical lower starting point for small quantized models; 32 GB is preferable for larger models and multitasking.
- Use a 2K–4K context initially.
- Prefer Ollama for a simple first run or llama.cpp for explicit CPU/GPU tuning.
- LM Studio is a good choice if a GUI is desired.
- Treat vLLM as an advanced option rather than the default laptop runtime.

### Single 24 GB GPU workstation
- Start with 7B–14B Q4_K_M or Q5_K_M.
- A 14B Q8_0 model may fit in some configurations, but leave room for KV cache and runtime overhead.
- 30B–32B Q4_K_M is close to the practical boundary: the model file alone may consume most of the card, so context length and partial CPU offload matter.
- 70B Q4 cannot be fully resident on a single 24 GB GPU.
- Use llama.cpp for flexible GGUF and hybrid offload, Ollama for simple local use, LM Studio for GUI operation, and vLLM for throughput-oriented serving with a compatible model format and backend.

## 6. Security and operational considerations

- Bind development servers to `127.0.0.1` unless remote access is explicitly required.
- If binding to a LAN interface, use firewall rules and authentication where supported.
- Do not expose an unauthenticated inference endpoint directly to the public internet.
- Treat prompts, uploaded documents, logs, and model caches as potentially sensitive.
- Verify model licences and acceptable-use terms before commercial deployment.
- Pin runtime versions and record model identifiers, quantization, hashes, and hardware for reproducibility.
- Keep downloaded model weights outside Git; use documented download commands instead.

## 7. Conclusion

There is no single best local inference runtime. Ollama and LM Studio lower the barrier to entry; llama.cpp offers the broadest practical control for GGUF-based CPU and consumer-GPU deployments; and vLLM is the strongest candidate in this comparison for throughput-oriented serving on supported accelerators.

The recommended evaluation sequence is:
1. Establish a baseline with Ollama or LM Studio.
2. Use llama.cpp to understand quantization, CPU performance, and GPU offload.
3. Evaluate vLLM if the use case requires concurrent serving.
4. Benchmark the same model, prompt, context, and hardware before selecting a production runtime.

## References

See the [source register](../references/sources.md) for official documentation and supporting material.
