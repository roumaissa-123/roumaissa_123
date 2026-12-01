from fastapi import FastAPI
from app.schemas import APIRequestLog, AnomalyResponse
from app.detector import AnomalyDetector

app = FastAPI(
    title="API Anomaly Detection Service",
    description="خدمة لكشف الطلبات غير الطبيعية في واجهات برمجة التطبيقات باستخدام التعلم الآلي",
    version="1.0.0"
)

detector = AnomalyDetector()

@app.get("/")
def home():
    return {"message": "API Anomaly Detection Service is running!"}

@app.post("/analyze", response_model=AnomalyResponse)
def analyze_request(log: APIRequestLog):
    result = detector.predict(log.model_dump())
    return result
