from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
from typing import List

app = FastAPI(title="ML API", version="1.0.0")


class PredictionRequest(BaseModel):
    features: List[float]


class PredictionResponse(BaseModel):
    prediction: float
    confidence: float


@app.get("/")
def read_root():
    """Root endpoint"""
    return {"message": "Welcome to ML API"}


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    """Make a prediction based on input features"""
    features = np.array(request.features)
    
    # Simple mock prediction logic
    prediction = np.sum(features) / len(features)
    confidence = 0.95
    
    return PredictionResponse(
        prediction=float(prediction),
        confidence=confidence
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
