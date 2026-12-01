import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

class AnomalyDetector:
    def __init__(self):
        # contamination=0.05 تعني أننا نتوقع وجود 5% من البيانات كحالات شاذة
        self.model = IsolationForest(n_estimators=100, contamination=0.05, random_state=42)
        self.is_trained = False
        self._train_initial_model()

    def _train_initial_model(self):
        # توليد بيانات تدريب افتراضية تمثل السلوك الطبيعي للـ API
        np.random.seed(42)
        normal_data = pd.DataFrame({
            "response_time_ms": np.random.normal(loc=150, scale=40, size=500),
            "payload_size_bytes": np.random.normal(loc=2048, scale=500, size=500),
            "status_code": np.random.choice([200, 201, 204], size=500, p=[0.85, 0.1, 0.05]),
            "requests_per_minute": np.random.normal(loc=20, scale=8, size=500)
        })
        self.model.fit(normal_data)
        self.is_trained = True

    def predict(self, log_data: dict) -> dict:
        df = pd.DataFrame([log_data])
        # التنبؤ: 1 تعني طبيعي، -1 تعني شاذ
        prediction = self.model.predict(df)[0]
        # حساب درجة الشذوذ (كلما قلت القيمة زادت احتمالية الشذوذ)
        score = float(self.model.decision_function(df)[0])
        
        is_anomaly = True if prediction == -1 else False
        return {
            "is_anomaly": is_anomaly,
            "status": "Anomaly Detected" if is_anomaly else "Normal",
            "anomaly_score": round(score, 4)
        }
