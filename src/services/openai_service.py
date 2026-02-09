import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class AIService:
    def __init__(self):
        # Initializing the client with the API key from .env
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def get_ai_completion(self, prompt: str) -> str:
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o", # Or "gpt-3.5-turbo"
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            # In a real app, you'd log this properly
            return f"Error calling OpenAI: {str(e)}"