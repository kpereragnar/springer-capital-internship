# Source Register

The following sources are primarily official project documentation. Check them again before implementation because installation instructions, hardware matrices, and supported versions change.

## Ollama

1. [Ollama — Download and installation](https://ollama.com/download)
2. [Ollama — Linux installation](https://ollama.com/download/linux)
3. [Ollama — GPU support documentation](https://github.com/ollama/ollama/blob/main/docs/gpu.mdx)
4. [Ollama model library](https://ollama.com/library)

## llama.cpp and GGUF

5. [llama.cpp GitHub repository](https://github.com/ggml-org/llama.cpp)
6. [llama.cpp build documentation](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md)
7. [llama.cpp quantization documentation](https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md)
8. [llama.cpp server documentation](https://github.com/ggml-org/llama.cpp/tree/master/tools/server)
9. [llama.cpp releases and prebuilt backends](https://github.com/ggml-org/llama.cpp/releases)

## LM Studio

10. [LM Studio system requirements](https://lmstudio.ai/docs/app/system-requirements)
11. [LM Studio local server](https://lmstudio.ai/docs/developer/core/server)
12. [LM Studio offline operation](https://lmstudio.ai/docs/app/offline)
13. [LM Studio REST API](https://lmstudio.ai/docs/developer/rest)

## vLLM

14. [vLLM GPU installation and hardware support](https://docs.vllm.ai/en/stable/getting_started/installation/gpu/)
15. [vLLM quantization support](https://docs.vllm.ai/en/latest/features/quantization/)
16. [vLLM documentation](https://docs.vllm.ai/en/stable/)

## GGUF sizing reference

17. [Measured GGUF quantization sizes](https://heytensor.com/tools/gguf-quantization-size-table.html) — secondary reference; use exact model artifacts for final sizing.

## Research notes

- Official documentation should take precedence for installation and compatibility.
- Secondary sizing tables are useful for estimates but should be cross-checked against the actual GGUF file.
- Hardware throughput estimates in this report are not attributed to a single published benchmark because they are planning ranges across differing hardware.
- Add access date, model revision, and software version when a source is used to support a specific benchmark or implementation decision.
