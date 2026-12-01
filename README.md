# 🛡️ API Anomaly Detection Service

خدمة مبنية باستخدام **FastAPI** و **Scikit-learn** لكشف السلوك غير الطبيعي (Anomalies) في طلبات واجهات برمجة التطبيقات (APIs) في الوقت الفعلي باستخدام خوارزمية **Isolation Forest**.

## 🚀 طريقة التشغيل محلياً

1. **تثبيت المكتبات:**
```bash
pip install -r requirements.txt
```

2. **تشغيل الخادم:**
```bash
uvicorn app.main:app --reload
```

3. **اختبار الواجهة:**
افتح المتصفح وانتقل إلى الرابط: `http://127.0.0` لتجربة إرسال الطلبات عبر واجهة Swagger التفاعلية.

## 🧪 تشغيل الاختبارات
```bash
pytest
```
