# Container Image Optimization

**Springer Capital Internship – Week 02, Task 02**

## 1. Project Overview

This project evaluates Docker container image optimization using a FastAPI application that performs machine-learning inference with ONNX Runtime.

The exercise compares a baseline Docker image against an optimized image, focusing on:

- Container image size.
- Docker build architecture.
- Runtime memory consumption.
- Application inference latency.
- Container runtime security.
- Functional equivalence.

## 2. Application Architecture

The application uses:

| Component | Technology |
|---|---|
| API framework | FastAPI |
| ASGI server | Uvicorn |
| Machine-learning runtime | ONNX Runtime |
| Numerical processing | NumPy |
| Model format | ONNX |
| Containerization | Docker |

The application exposes three endpoints:

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Application information |
| `/health` | GET | Health check |
| `/predict` | POST | Model inference |

The ONNX model is a small synthetic demonstration model. It is intended for testing container optimization and inference functionality, not production classification.

## 3. Project Structure

```text
Task-02-Container-Image-Optimization/
├── README.md
├── app/
│   ├── Dockerfile.baseline
│   ├── Dockerfile.optimized
│   ├── .dockerignore
│   ├── requirements.txt
│   ├── src/
│   │   ├── app.py
│   │   └── generate_model.py
│   └── artifacts/
│       └── classifier.onnx
├── benchmarks/
│   └── benchmark-results.csv
├── compose/
├── docs/
│   └── optimization-analysis.md
└── references/
````

## **4. Optimization Techniques**

The optimized Docker image applies the following techniques:

1. **Slim base image:** Uses `python:3.12-slim` instead of the full `python:3.12` image.
2. **Multi-stage build:** Separates dependency installation from the final runtime image.
3. **Virtual environment:** Installs dependencies in an isolated Python environment.
4. **Non-root execution:** Runs the application as `appuser` rather than root.
5. **Python runtime configuration:** Disables bytecode generation and enables unbuffered output.
6. **Docker build context optimization:** Uses `.dockerignore` to exclude unnecessary files.

## **5. Requirements**

- Docker Engine.
- Docker Buildx.
- GNU Time for build-process timing.
- curl for endpoint testing.

The application dependencies are pinned in `app/requirements.txt`.

## **6. Building the Images**

Run the following commands from the `app/` directory.

### **Baseline image**

```
docker build -f Dockerfile.baseline -t springer-ai:baseline .
```

### **Optimized image**

```
docker build -f Dockerfile.optimized -t springer-ai:optimized .
```

## **7. Running the Containers**

### **Baseline container**

```
docker run -d \
  --name springer-baseline \
  -p 8001:8000 \
  springer-ai:baseline
```

### **Optimized container**

```
docker run -d \
  --name springer-optimized \
  -p 8002:8000 \
  springer-ai:optimized
```

## **8. Functional Validation**

Check the health endpoints:

```
curl http://localhost:8001/health
curl http://localhost:8002/health
```

Expected response:

```
{"status":"healthy"}
```

Test inference:

```
curl -X POST http://localhost:8001/predict \
  -H "Content-Type: application/json" \
  -d '{"features":[1.0,2.0,3.0,4.0]}'
```

Repeat against the optimized image by changing port `8001` to `8002`.

Both images should return identical prediction probabilities for the same input.

## **9. Benchmark Results**

The following results were obtained during the local experiment.

### **Image size**

| Metric           | Baseline            | Optimized         |
| ---------------- | ------------------- | ----------------- |
| Image size       | 1,368,845,288 bytes | 369,371,737 bytes |
| Approximate size | 1.275 GiB           | 0.344 GiB         |

**Image size reduction: 73.02%**

Approximately 953.17 MiB was saved.

### **Runtime memory**

| Metric       | Baseline  | Optimized |
| ------------ | --------- | --------- |
| Memory usage | 79.09 MiB | 91.08 MiB |

The optimized container used approximately 11.99 MiB more memory during the observed light workload.

### **Inference latency**

Repeated benchmark results (90 requests per image):

| Metric  | Baseline  | Optimized |
| ------- | --------- | --------- |
| Average | 5.317 ms  | 5.441 ms  |
| Median  | 4.761 ms  | 4.642 ms  |
| Minimum | 3.013 ms  | 2.920 ms  |
| Maximum | 14.544 ms | 23.869 ms |

The average latency was broadly comparable between the two images.

### **Runtime security**

| Image     | Runtime identity  |
| --------- | ----------------- |
| Baseline  | root (UID 0)      |
| Optimized | appuser (UID 999) |

The optimized image runs under a dedicated non-root account.

Detailed results and methodology are available in:

- `docs/optimization-analysis.md`
- `benchmarks/benchmark-results.csv`

## **10. Limitations**

- The experiment was conducted on a local machine with two CPUs and approximately 3.8 GiB of Docker memory.
- No GPU was available for GPU-based inference testing.
- The ONNX model is synthetic and intended for demonstration.
- Memory measurements represent a light workload, not a stress test.
- Latency measurements were sequential and did not simulate concurrent production traffic.
- Build durations were affected by network download conditions.
- GNU Time measurements represent Docker CLI resource usage, not total Docker daemon or BuildKit resource consumption.

## **11. Conclusion**

The optimized Docker image achieved a 73.02% reduction in image size while preserving the tested application functionality.

The optimized image also introduced non-root execution through a dedicated application user.

Although runtime memory usage was slightly higher and inference latency remained broadly comparable, the exercise demonstrated that container optimization should evaluate image footprint, runtime performance, resource consumption, and security independently.

The optimized image provides a substantially smaller deployment artifact with improved runtime privilege isolation.
