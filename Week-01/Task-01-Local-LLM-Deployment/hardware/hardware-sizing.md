# Hardware Sizing: Model Size, Quantization, RAM/VRAM, and Throughput

## Important interpretation

The figures below are **planning estimates**, not vendor guarantees or measured benchmark results. Tokens/second depend heavily on the exact model architecture, CPU/GPU, memory bandwidth, backend, context length, prompt length, batch size, driver, runtime version, and thermal/power limits.

- **RAM minimum** means a practical system-memory budget for loading and running a model, not merely the downloaded file size.
- **VRAM minimum** means approximate memory for mostly/full GPU residency at a modest context, including a small allowance for runtime overhead. Real requirements can be higher.
- **CPU tok/s** is a broad estimate for a modern 8-core laptop-class CPU with adequate memory bandwidth.
- **24 GB GPU tok/s** is a broad estimate for a single high-end consumer GPU in the RTX 3090/4090 performance class, with the model fully or mostly GPU-resident where possible.
- Prompt processing (prefill) and generated-token speed (decode) are different measurements. The tok/s ranges below refer to approximate decode speed.

## Approximate model file sizes

Values are rounded estimates in decimal GB. Real GGUF files vary by model and tensor mix.

| Parameter class | Q4_K_M | Q5_K_M | Q6_K | Q8_0 |
|---:|---:|---:|---:|---:|
| 7B | 4.3 GB | 5.0 GB | 5.7 GB | 7.4 GB |
| 8B | 4.9 GB | 5.7 GB | 6.6 GB | 8.5 GB |
| 14B | 8.6 GB | 10.0 GB | 11.5 GB | 14.9 GB |
| 32B | 19.6 GB | 22.8 GB | 26.3 GB | 34.0 GB |
| 70B | 42.8 GB | 49.9 GB | 57.4 GB | 74.4 GB |

These are derived from approximate effective bits-per-weight and should not replace checking the exact downloadable artifact size. Some measured GGUF model files differ due to architecture and tensor composition.

## Practical hardware sizing and expected decode speed

| Model | Quant | Approx. file | Practical system RAM | Approx. VRAM for mostly/full GPU | CPU decode estimate | 24 GB GPU decode estimate |
|---|---|---:|---:|---:|---:|---:|
| 7B | Q4_K_M | 4.3 GB | 8–12 GB | 6–8 GB | 3–12 tok/s | 35–100 tok/s |
| 7B | Q5_K_M | 5.0 GB | 10–14 GB | 7–9 GB | 2–10 tok/s | 30–90 tok/s |
| 7B | Q8_0 | 7.4 GB | 12–16 GB | 9–11 GB | 2–8 tok/s | 25–75 tok/s |
| 8B | Q4_K_M | 4.9 GB | 10–14 GB | 7–9 GB | 3–10 tok/s | 30–85 tok/s |
| 8B | Q5_K_M | 5.7 GB | 10–16 GB | 8–10 GB | 2–9 tok/s | 28–80 tok/s |
| 8B | Q8_0 | 8.5 GB | 14–18 GB | 10–13 GB | 1.5–7 tok/s | 22–65 tok/s |
| 14B | Q4_K_M | 8.6 GB | 16–24 GB | 11–14 GB | 1–5 tok/s | 18–50 tok/s |
| 14B | Q5_K_M | 10.0 GB | 18–26 GB | 13–16 GB | 1–4 tok/s | 15–45 tok/s |
| 14B | Q8_0 | 14.9 GB | 24–32 GB | 18–21 GB | 0.7–3 tok/s | 10–30 tok/s |
| 32B | Q4_K_M | 19.6 GB | 32–48 GB | 22–26+ GB | 0.3–2 tok/s | 5–18 tok/s with offload/low context; not guaranteed fully resident |
| 32B | Q5_K_M | 22.8 GB | 40–64 GB | 26–30+ GB | 0.2–1.5 tok/s | Partial offload; often constrained |
| 32B | Q8_0 | 34.0 GB | 48–64+ GB | 38–42+ GB | 0.1–1 tok/s | Not fully resident; substantial offload |
| 70B | Q4_K_M | 42.8 GB | 64–96 GB | 46–52+ GB | 0.1–0.8 tok/s | Not fully resident; CPU/RAM offload |
| 70B | Q5_K_M | 49.9 GB | 80–128 GB | 54–60+ GB | 0.1–0.6 tok/s | Not fully resident; CPU/RAM offload |
| 70B | Q8_0 | 74.4 GB | 96–128+ GB | 80–86+ GB | Highly hardware-dependent | Not fully resident |

**Caution:** these performance ranges are deliberately broad and should not be used as a procurement guarantee. A low-power mobile CPU, dual-channel versus single-channel RAM, GPU generation, model architecture, and long context can move results substantially. Some model families (especially MoE) have different compute and memory behaviour from dense models.

## Context length and KV cache

Increasing context length increases KV-cache memory. In multi-user serving, cache use also grows with the number of active sequences. Therefore:
- Start at 2,048 or 4,096 tokens for initial tests.
- Increase context only after checking free RAM/VRAM.
- Record KV-cache precision and concurrency when benchmarking.
- Do not size a 24 GB GPU using model-file size alone.

## Recommendations

- **8–16 GB laptop RAM:** compact 1B–3B models are the safer starting point; 7B Q4 may be possible with low context and limited multitasking but can be constrained.
- **16 GB laptop RAM:** 3B–8B Q4 is a reasonable experimentation range; expect CPU inference to be slower than GPU inference.
- **32 GB laptop/workstation RAM:** 7B–14B Q4/Q5 CPU inference becomes more practical.
- **24 GB GPU + 64 GB system RAM:** 7B–14B can run comfortably; 32B Q4 may require careful context management or partial offload; 70B requires offload and is usually slow.

## Benchmarking checklist

Record:
- Exact model repository, revision, and file name.
- Quantization and file size.
- Runtime and version.
- CPU model, core count, RAM configuration.
- GPU model, VRAM, driver, and backend.
- Context length, prompt tokens, output tokens, batch/concurrency.
- Time to first token, prompt processing speed, decode tok/s, peak RAM and VRAM.
