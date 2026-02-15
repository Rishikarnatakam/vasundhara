
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load env variables if not already loaded
load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if API_KEY:
    genai.configure(api_key=API_KEY)
else:
    print("Warning: GOOGLE_API_KEY not found in environment.")

def get_agronomic_advice(prompt: str) -> str:
    """
    Sends the prompt to Google Gemini and returns the text response.
    """
    if not API_KEY:
        return "AI Advisor not configured (Missing API Key)."
        
    try:
        # Use a model appropriate for text generation
        # 'gemini-pro' or 'gemini-2.0-flash' are good candidates.
        # Let's try to grab a valid model or default to gemini-2.0-flash
        model = genai.GenerativeModel('gemini-2.0-flash') 
        
        response = model.generate_content(prompt)
        
        if response.text:
            return response.text
        else:
            return "AI returned no text."
            
    except Exception as e:
        return f"Error getting AI advice: {str(e)}"
