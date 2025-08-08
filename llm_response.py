import google.generativeai as genai
from transformers import pipeline

# Configure Gemini API
genai.configure(api_key="AIzaSyDwenD_N4-FX6DA-eDufGsTBT-4XT3ujdE")

# Load Gemini model
model = genai.GenerativeModel("gemini-2.0-flash")

# Load sentiment analysis pipeline
sen_model = pipeline("sentiment-analysis")  # fixed spelling

# Function to generate health info and analysis
def generate_health_info(patient_info: dict):
    # Construct prompt using patient info
    prompt = f"""
    Now you are my health assistant.
    Analyze the following patient information:
    Name: {patient_info["name"]}
    Age: {patient_info["Age"]}
    Weight: {patient_info["Weight"]}
    Medical History: {patient_info["history"]}
    Symptoms: {patient_info["symptoms"]}

    Ask these clarifying questions:
    1. Since when have you been experiencing the symptoms?
    2. Are there any recent changes in your sleep pattern, diet, or physical activity?
    3. Are you currently taking medication for your conditions?
    4. Do you have any known allergies?
    5. Do you smoke or consume alcohol?
    6. Is there a family history of similar symptoms?

    After asking, provide a health recommendation or analysis.
    """

    # Generate response from Gemini
    response = model.generate_content(prompt)

    # Get the generated text
    generated_text = response.text

    # Analyze sentiment
    sentiment = sen_model(generated_text)

    # Return analysis and sentiment
    return {
        "health_analysis": generated_text,
        "sentiment": sentiment
    }

# Optional: Separate sentiment analysis function
def analyse_sentiment(text):
    sentiment = sen_model(text)
    return sentiment
