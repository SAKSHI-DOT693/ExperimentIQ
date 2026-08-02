import google.generativeai as genai

from llm.config import GEMINI_API_KEY
from utils.logger import setup_logger

logger = setup_logger()

genai.configure(api_key=GEMINI_API_KEY)

class GeminiProvider:
    def __init__(self):
        self.model = genai.GenerativeModel("gemini-1.5-flash")

    def generate(self, prompt):
        logger.info("Sending request to Gemini API")
        response = self.model.generate_content(prompt)
        logger.info("Gemini API response received")
        return response.text