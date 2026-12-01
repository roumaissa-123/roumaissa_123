import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

class AnomalyDetector:
    def __init__(self):
        self.model = IsolationForest(n_estimators=100, contamination=0.05, random_state=42)
        self.is_trained = False
        self._train_initial_model()

    def _train_initial_model(self):
        np.random.seed(42)
        normal_data = pd.DataFrame({
            "response_time_ms": np.random.normal(loc=150, scale=40, size=500),
            "payload_size_bytes": np.random.normal(loc=2048, scale=500, size=500),
            "status_code": np.random.choice(list((200, 201, 404)), size=500, p=list((0.9, 0.05, 0.05))),
            "requests_per_minute": np.random.normal(loc=20, scale=8, size=500)
        })
        self.model.fit(normal_data)
        self.is_trained = True

    def predict(self, log_data: dict) -> dict:
        df = pd.DataFrame([log_data])
        prediction = self.model.predict(df)[0]
        score = float(self.model.decision_function(df)[0])
        
        is_anomaly = True if prediction == -1 else False
        return {
            "is_anomaly": is_anomaly,
            "status": "Anomaly Detected" if is_anomaly else "Normal",
            "anomaly_score": round(score, 4)
        }
