from google import genai

from llm.config import GEMINI_API_KEY
from utils.logger import setup_logger


logger = setup_logger()


class GeminiProvider:

    def __init__(self):

        self.client = genai.Client(
            api_key=GEMINI_API_KEY
        )


    def generate(self, prompt):

        logger.info("Sending request to Gemini API")

        response = self.client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )

        logger.info("Gemini API Response Received")

        return response.text