import os
from dotenv import load_dotenv
from openai import OpenAI
from google import genai

load_dotenv()


class LLMClient:

    def __init__(self):
        self.groq_key = os.getenv("GROQ_API_KEY")
        self.gemini_key = os.getenv("GEMINI_API_KEY")

        self.groq_client = None
        self.gemini_client = None

        if self.groq_key:
            self.groq_client = OpenAI(
                api_key=self.groq_key,
                base_url="https://api.groq.com/openai/v1"
            )

        if self.gemini_key:
            self.gemini_client = genai.Client(
                api_key=self.gemini_key
            )

    def generate(self, provider, model, system_prompt, message):

        if provider == "groq":
            if not self.groq_client:
                raise ValueError("Groq API key is missing.")

            response = self.groq_client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": message}
                ]
            )

            return response.choices[0].message.content

        elif provider == "gemini":
            if not self.gemini_client:
                raise ValueError("Gemini API key is missing.")

            response = self.gemini_client.models.generate_content(
                model=model,
                contents=f"{system_prompt}\n\nUser request: {message}"
            )

            return response.text

        else:
            raise ValueError(f"Unsupported provider: {provider}")