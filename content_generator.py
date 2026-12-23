"""OpenAI-backed content generation, refinement, and text metrics."""
from typing import Optional
from config import OPENAI_API_KEY, OPENAI_MODEL
from prompt_templates import build_prompt

class ContentGenerationError(RuntimeError):
    """Raised when the AI service cannot return usable content."""

def count_words(text: str) -> int:
    return len((text or "").split())

def count_characters(text: str) -> int:
    return len(text or "")

class ContentGenerator:
    def __init__(self, api_key: Optional[str] = None, model: Optional[str] = None, client=None):
        self.api_key = (api_key if api_key is not None else OPENAI_API_KEY).strip()
        self.model = model or OPENAI_MODEL
        self.client = client
        if self.client is None and self.api_key:
            try:
                from openai import OpenAI
                self.client = OpenAI(api_key=self.api_key, timeout=30.0, max_retries=1)
            except ImportError as exc:
                raise ContentGenerationError(
                    "The OpenAI package is not installed. Run: pip install -r requirements.txt"
                ) from exc

    def _request(self, prompt: str) -> str:
        if not self.client:
            raise ContentGenerationError(
                "OpenAI API key is missing. Add OPENAI_API_KEY to your .env file, then restart the app."
            )
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.75,
            )
            content = response.choices[0].message.content
            if not isinstance(content, str) or not content.strip():
                raise ContentGenerationError("The AI service returned empty content. Please try again.")
            return content.strip()
        except ContentGenerationError:
            raise
        except Exception as exc:
            message = str(exc).lower()
            if "401" in message or "authentication" in message or "api key" in message:
                detail = "The API key was rejected. Check that your OpenAI key is valid."
            elif "429" in message or "rate limit" in message:
                detail = "The API rate limit was reached. Wait briefly and try again."
            elif "connection" in message or "timeout" in message or "network" in message:
                detail = "A network error prevented the request. Check your internet connection and retry."
            else:
                detail = "Content generation failed. Check your API configuration and try again."
            raise ContentGenerationError(detail) from exc

    def generate(self, topic: str, content_type: str, tone: str, additional_instructions: str = "") -> str:
        prompt = build_prompt(topic, content_type, tone, additional_instructions)
        return self._request(prompt)

    def refine(self, content: str, instructions: str) -> str:
        if not (content or "").strip():
            raise ValueError("There is no generated content to refine.")
        if not (instructions or "").strip():
            raise ValueError("Enter instructions describing how to refine the content.")
        prompt = (
            "Improve the following content according to the user's instructions. Preserve its topic "
            "and intended content type. Return only the revised content.\n\n"
            f"Instructions: {instructions.strip()}\n\nContent:\n{content.strip()}"
        )
        return self._request(prompt)
