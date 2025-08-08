from fastapi import FastAPI
from pydantic import BaseModel
from llm_response import generate_health_info, analyse_sentiment  # Fixed function name

app = FastAPI()

# Define request model
class PatientData(BaseModel):
    name: str
    Age: int
    Weight: float
    history: str
    symptoms: str

# Define prediction endpoint
@app.post('/predict')
def prediction(data: PatientData):
    # Convert request to dictionary
    patient_dict = data.dict()

    # Generate AI response using Gemini
    generated_res = generate_health_info(patient_dict)

    # Perform sentiment analysis on history + symptoms
    sentiment_res = analyse_sentiment(data.history + " " + data.symptoms)

    # Return both results
    return {
        "AI_Response": generated_res["health_analysis"],
        "Sentiment_Analysis": sentiment_res,
    }
