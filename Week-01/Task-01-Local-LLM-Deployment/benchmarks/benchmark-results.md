# Benchmark Methodology and Results

## Status

No hardware benchmark has been executed as part of this research draft. The hardware sizing document contains estimates only. Populate the results table after running tests on identified hardware.

## Objective

Compare local inference runtimes using the same model, quantization, prompt, output length, context length, and hardware wherever possible.

## Test matrix

| Runtime | Model | Quantization/format | Backend | Context | Concurrency | Result |
|---|---|---|---|---:|---:|---|
| Ollama | TBD | TBD | CPU/GPU | 4096 | 1 | Pending |
| llama.cpp | TBD | GGUF TBD | CPU/CUDA | 4096 | 1 | Pending |
| LM Studio | TBD | GGUF TBD | CPU/GPU | 4096 | 1 | Pending |
| vLLM | TBD | Supported HF format/quant | CUDA | 4096 | 1 | Pending |

## Metrics to collect

- Model load time (seconds).
- Time to first token (seconds).
- Prompt processing throughput (tokens/second).
- Generation/decode throughput (tokens/second).
- Peak system RAM (GB).
- Peak GPU VRAM (GB).
- GPU utilisation (%).
- CPU utilisation (%).
- Power and thermal behaviour, if available.
- Errors, OOM events, or fallback to CPU.

## Procedure

1. Record exact hardware, OS, driver, runtime, and runtime version.
2. Download one model revision and record the exact file/hash.
3. Use identical prompt text and a fixed output-token limit.
4. Warm up the model before collecting timed results.
5. Run at least three repetitions and report median and range.
6. Keep context length and concurrency fixed for direct comparisons.
7. Monitor memory during both prompt processing and generation.
8. Report failed runs and configuration changes; do not silently omit them.

## Results template

| Runtime/version | Model/revision | Hardware/backend | Context | TTFT (s) | Prompt tok/s | Decode tok/s | Peak RAM | Peak VRAM | Notes |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| Pending | Pending | Pending | 4096 | — | — | — | — | — | Not yet measured |

## Interpretation cautions

- Prompt processing and generation speed are different.
- A short prompt can make time-to-first-token look unusually good.
- Long context increases KV-cache use and can reduce throughput.
- Batch size and concurrency can improve aggregate throughput while increasing latency for an individual request.
- Different model architectures are not directly comparable by parameter count alone.
- Do not label estimated values as measured benchmark results.
