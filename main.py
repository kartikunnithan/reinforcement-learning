import config
from google import genai
from google.genai import types
import os
client=genai.Client(api_key=config.GEMINI_API_KEY)
def generate_response(prompt,temperature=0.3):
    try:
        contents=[types.Content(role="user",parts=[types.Part.from_text(text=prompt)])]
        config_paramas=types.GenerateContentConfig(temperature=temperature)
        response=client.models.generate_content(
            model="gemini-2.0-flash",contents=contents,config=config_paramas
        )
        return response.text
    except Exception as e:
        return f"Error:{str(e)}"
def reinforcement_learning():
    print("\n-----------REINFORCEMENT LEARNING--------\n")
    prompt=input("Enter the prompt:")
    initial_response=generate_response(prompt)
    print("\n************INITIAL AI RESPONSE***********\n")
    print(initial_response)
    rating=input("Enter a rating(1-Bad 5-Good):")
    feedback=input("Provide a feedback for improvement:")
    improved_response=f"{initial_response} (Improved bases on your feedback:{feedback})"
    print("\n---------AI IMPROVED FEEDBACK-------------\n")
    print(improved_response)
reinforcement_learning()