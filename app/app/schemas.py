from pydantic import BaseModel, Field

class APIRequestLog(BaseModel):
    response_time_ms: float = Field(..., example=120.5, description="زمن الاستجابة بالملي ثانية")
    payload_size_bytes: int = Field(..., example=1024, description="حجم البيانات المرسلة بالبايت")
    status_code: int = Field(..., example=200, description="رمز حالة HTTP")
    requests_per_minute: int = Field(..., example=15, description="عدد الطلبات في الدقيقة من نفس المصدر")

class AnomalyResponse(BaseModel):
    is_anomaly: bool
    status: str
    anomaly_score: float
