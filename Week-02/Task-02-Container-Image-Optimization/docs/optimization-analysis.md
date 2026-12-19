# Container Image Optimization Analysis

## 1. Project Overview

This project evaluates Docker container image optimization for a FastAPI application that performs machine-learning inference using ONNX Runtime.

The objective was to reduce container image size, improve runtime security, and preserve application functionality while measuring the effect of the changes on resource consumption and inference latency.

Two Docker images were developed:

- Baseline: Built using `python:3.12`.
- Optimized: Built using `python:3.12-slim` and a multi-stage Docker build.

## 2. Optimization Techniques

The following techniques were applied:

### 2.1 Lightweight Base Image

The optimized Dockerfile uses `python:3.12-slim` instead of the full `python:3.12` image.

This reduces the amount of unnecessary operating-system packages and files included in the final image.

### 2.2 Multi-Stage Build

The optimized Dockerfile separates dependency installation from the final runtime environment.

- Builder stage: Creates a Python virtual environment and installs application dependencies.
- Runtime stage: Copies the virtual environment and application files into a fresh slim image.

This prevents builder-stage components from being included in the final runtime image.

### 2.3 Non-Root Execution

A dedicated system user and group were created:

- User: `appuser`
- Group: `appgroup`

The optimized container uses the `USER appuser` instruction instead of running the application as root.

### 2.4 Python Runtime Configuration

The optimized image includes:

- `PYTHONDONTWRITEBYTECODE=1`
- `PYTHONUNBUFFERED=1`

These settings prevent Python bytecode file generation and ensure unbuffered application output.

### 2.5 Docker Build Context Exclusion

A `.dockerignore` file excludes unnecessary files and directories, including virtual environments, Git metadata, Python cache files, and test caches.

## 3. Image Size Comparison

Image sizes were obtained using Docker image inspection.

| Metric | Baseline | Optimized |
|---|---:|---:|
| Image size (bytes) | 1,368,845,288 | 369,371,737 |
| Image size (GiB) | 1.275 | 0.344 |

Image size reduction:

- Space saved: 999,473,551 bytes.
- Percentage reduction: 73.02%.
- Approximate space saved: 953.17 MiB.

The optimized image is approximately 73% smaller than the baseline image.

The reduction is primarily attributable to the lightweight base image and the exclusion of build-stage components from the final runtime image.

## 4. Build-Time Observations

The builds completed successfully.

| Metric | Baseline | Optimized |
|---|---:|---:|
| BuildKit reported duration | 160.1 seconds | 638.3 seconds |
| GNU time elapsed | 164.44 seconds | 638.56 seconds |
| GNU time maximum RSS | 56,772 KB | 59,168 KB |
| Exit status | 0 | 0 |

The optimized build took longer because dependency installation required approximately 608.7 seconds under slow network conditions.

The baseline dependency installation took approximately 153.9 seconds.

The optimized build also required additional pip timeout and retry settings to complete successfully.

These build durations are not a controlled comparison of Dockerfile build efficiency because network download conditions differed substantially.

GNU time measured the Docker CLI process, not the complete resource consumption of the Docker daemon or BuildKit.

## 5. Functional Validation

Both containers were started successfully and tested independently.

| Validation | Baseline | Optimized |
|---|---|---|
| Container startup | Passed | Passed |
| Health endpoint | HTTP 200 | HTTP 200 |
| Prediction endpoint | Passed | Passed |
| ONNX inference | Passed | Passed |

The health endpoint returned:

`{"status":"healthy"}`

Both containers were also tested with the same prediction input:

`{"features":[1.0,2.0,3.0,4.0]}`

Both returned identical probabilities:

- Class 0: 0.06086968258023262
- Class 1: 0.033405981957912445
- Class 2: 0.9057243466377258

This confirms that the image optimization preserved the tested inference behaviour.

## 6. Runtime Memory Comparison

Ten memory samples were collected from both running containers using Docker statistics.

| Metric | Baseline | Optimized |
|---|---:|---:|
| Average memory usage | 79.09 MiB | 91.08 MiB |
| Minimum memory usage | 79.09 MiB | 91.08 MiB |
| Maximum memory usage | 79.09 MiB | 91.08 MiB |

The optimized container used approximately 11.99 MiB more memory, representing a 15.17% increase over the baseline measurement.

The results demonstrate that reducing image size does not automatically reduce runtime memory consumption.

These readings represent a small local test under the observed workload, not a comprehensive memory stress test.

## 7. Inference Latency Comparison

Inference latency was measured using HTTP requests to the `/predict` endpoint.

The benchmark used:

- Identical input features.
- One warm-up request before each initial measurement.
- 30 initial measured requests per image.
- Three additional rounds of 30 requests per image.
- Sequential requests.
- Alternating test order during the repeated rounds.

### Initial 30-request measurements

| Metric | Baseline | Optimized |
|---|---:|---:|
| Average latency | 4.244 ms | 5.827 ms |
| Median latency | 3.666 ms | 5.317 ms |
| Minimum latency | 2.544 ms | 4.085 ms |
| Maximum latency | 8.921 ms | 10.602 ms |

### Repeated benchmark: 90 requests per image

| Metric | Baseline | Optimized |
|---|---:|---:|
| Average latency | 5.317 ms | 5.441 ms |
| Median latency | 4.761 ms | 4.642 ms |
| Minimum latency | 3.013 ms | 2.920 ms |
| Maximum latency | 14.544 ms | 23.869 ms |

The repeated benchmark showed approximately 2.32% higher average latency for the optimized image, while its median latency was slightly lower.

The results indicate broadly comparable inference performance.

The latency differences should not be attributed directly to the base image because runtime scheduling, background activity, and local measurement variability may affect the results.

## 8. Runtime Security Comparison

The runtime identity was verified using the `id` command inside each container.

### Baseline

`uid=0(root) gid=0(root) groups=0(root)`

### Optimized

`uid=999(appuser) gid=999(appgroup) groups=999(appgroup)`

The optimized container runs under a dedicated non-root account.

This follows the principle of least privilege and reduces the potential impact of application compromise.

## 9. Limitations

The following limitations apply to the experiment:

1. The benchmark was conducted on a local machine with approximately 3.8 GiB of available Docker memory and two CPUs.
2. No GPU was available; therefore, GPU-based inference comparisons were not performed.
3. The ONNX model is a small synthetic demonstration model, not a production-trained classifier.
4. Memory measurements were collected under a light workload.
5. Latency measurements were sequential and did not evaluate concurrent users or production traffic.
6. Build-time comparisons were affected by inconsistent network download conditions.
7. The GNU time measurements represent Docker CLI resource usage rather than total Docker daemon and BuildKit resource usage.

## 10. Conclusion

The container optimization exercise successfully reduced the Docker image size from approximately 1.275 GiB to 0.344 GiB, achieving a 73.02% reduction.

The optimized image retained the application's tested functionality, returned identical inference results, and introduced a non-root runtime user.

However, the optimized image showed slightly higher memory consumption and broadly comparable inference latency rather than a measurable performance improvement.

The findings demonstrate that effective container optimization should consider image footprint, build architecture, runtime security, memory consumption, and application performance as separate evaluation criteria.

Overall, the optimization achieved its primary objective of reducing container image size while preserving the tested application functionality and improving runtime privilege isolation.
