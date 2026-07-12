import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "llama-3.3-70b-versatile"


def create_itinerary(destination, days, budget):
    prompt = f"""
You are an expert AI Travel Planner.

Create a detailed {days}-day itinerary for {destination}.

Budget: {budget}

Include:
1. Day-wise itinerary
2. Tourist attractions
3. Food recommendations
4. Transportation
5. Estimated daily expenses
6. Travel tips

Format the response nicely using headings and bullet points.
"""

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"