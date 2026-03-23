import nltk

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
    nltk.download('punkt_tab')
import json
import re
from rapidfuzz import fuzz


def basic_chatbot_response(user_input):
    try:
        with open("symptoms_data.json", "r") as f:
            symptoms = json.load(f)
    except:
        return "Error loading symptom data."

    user_input = user_input.lower().strip()

    detected = []

    for symptom, disease in symptoms.items():

        if re.search(r'\b' + re.escape(symptom) + r'\b', user_input):
           detected.append((symptom, disease, 100))
           continue

        similarity = fuzz.ratio(symptom, user_input)

        if similarity > 85:
           detected.append((symptom, disease, similarity))

    if detected:

        response = "🩺 **AI Symptom Analysis Result:**\n\n"

        avg_conf = 0

        for symptom, disease, score in detected:
            avg_conf += score
            response += f"✅ **{symptom.title()}** → {disease} ({score}% match)\n"

        confidence = int(avg_conf / len(detected))

        response += f"\n📊 Overall Confidence: **{confidence}%**"
        response += "\n\n⚠️ This is AI-generated guidance, not medical diagnosis."

        return response

    return "🤖 AI could not confidently detect symptoms. Try describing differently."