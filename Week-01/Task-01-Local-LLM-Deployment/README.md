# Task 01 — Local LLM Deployment

## Objective

Evaluate four local inference options—Ollama, llama.cpp, LM Studio, and vLLM—with attention to CPU-only operation, consumer-GPU acceleration, quantization, deployment complexity, and practical hardware sizing.

## Deliverables

1. [Main research report](report/local-llm-deployment-report.md)
2. [Hardware sizing table](hardware/hardware-sizing.md)
3. [Laptop setup guide](guides/laptop-setup.md)
4. [24 GB GPU setup guide](guides/24gb-gpu-setup.md)
5. [Benchmark methodology](benchmarks/benchmark-results.md)
6. [Source register](references/sources.md)

## Scope and assumptions

- Primary deployment target: a single workstation or laptop, not a multi-node production cluster.
- CPU mode means inference without relying on a discrete GPU.
- Consumer-GPU mode assumes a single GPU with approximately 24 GB VRAM (for example, an RTX 3090 or RTX 4090 class card), subject to software and driver compatibility.
- GGUF sizing applies primarily to llama.cpp-compatible model files. Ollama may use GGUF internally for many model families, but its model packaging and runtime interface are higher-level.
- vLLM generally uses Hugging Face model formats and supported quantization backends; GGUF support is not equivalent to llama.cpp's broad GGUF-first workflow.
- Performance values in this research are indicative planning ranges, not benchmark claims. Replace them with measured results before making procurement or service-level decisions.

## Confidentiality

This work is maintained in a private repository for authorised review. Do not publish NDA-covered content, credentials, customer information, or proprietary material to public services.
