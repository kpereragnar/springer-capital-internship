
import os
import numpy as np
import onnxruntime as ort

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="AI Workload Inference API",
    description="Lightweight ONNX CPU inference service",
    version="1.0.0"
)


MODEL_PATH = os.getenv("MODEL_PATH", "/app/artifacts/classifier.onnx")

session = None


class PredictionRequest(BaseModel):
    features: list[float]


@app.on_event("startup")
def load_model():
    global session

    if not os.path.exists(MODEL_PATH):
        raise RuntimeError(f"ONNX model not found: {MODEL_PATH}")

    session = ort.InferenceSession(
        MODEL_PATH,
        providers=["CPUExecutionProvider"]
    )


@app.get("/")
def root():
    return {
        "service": "AI Workload Inference API",
        "model": "ONNX classifier",
        "provider": "CPUExecutionProvider"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy" if session is not None else "unavailable"
    }


@app.post("/predict")
def predict(request: PredictionRequest):
    if session is None:
        raise HTTPException(status_code=503, detail="Model unavailable")

    expected_features = session.get_inputs()[0].shape[1]

    if len(request.features) != expected_features:
        raise HTTPException(
            status_code=400,
            detail=f"Expected {expected_features} features"
        )

    input_name = session.get_inputs()[0].name
    input_data = np.array(
        [request.features],
        dtype=np.float32
    )

    output = session.run(None, {input_name: input_data})

    return {
        "prediction": output[0].tolist()
    }
