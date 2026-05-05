from transformers import pipeline
import json

generator = pipeline(
    "text-generation",
    model="gpt2",
    device=-1  # CPU
)

def generate_plan(event, budget, city):

    prompt = f"""
Create a JSON event plan.

Event: {event}
City: {city}
Budget: {budget}

Return JSON:
{{
  "timeline": ["Step 1", "Step 2"],
  "checklist": ["Task 1"],
  "vendors": ["venue", "catering"]
}}
"""

    result = generator(prompt, max_new_tokens=150)

    text = result[0]["generated_text"]

    start = text.find("{")
    end = text.rfind("}") + 1
    json_text = text[start:end]

    try:
        return json.loads(json_text)
    except:
        return {
            "timeline": ["Book venue", "Arrange vendors"],
            "checklist": ["Confirm bookings"],
            "vendors": ["venue", "catering"]
        }