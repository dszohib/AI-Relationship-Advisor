from fastapi import FastAPI
from pydantic import BaseModel
import joblib
from services.advice_engine import generate_advice

app = FastAPI(title="AI Relationship Compatibility Advisor")

model = joblib.load("models/compatibility_model.pkl")
ct = joblib.load("models/column_transformer.pkl")

class CoupleInput(BaseModel):
    person1_type: str
    person2_type: str
    conversation_style: str

@app.post("/predict-compatibility")
def predict(input: CoupleInput):
    X = ct.transform([[input.person1_type, input.person2_type, input.conversation_style]])
    score = model.predict(X)[0]
    advice = generate_advice(score)
    return {"compatibility_score": round(float(score),2), "advice": advice}