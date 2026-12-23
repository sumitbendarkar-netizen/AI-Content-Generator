"""Prompt templates for supported content types."""
from config import CONTENT_TYPES, TONES

def build_prompt(topic: str, content_type: str, tone: str, additional_instructions: str = "") -> str:
    topic = (topic or "").strip()
    if not topic:
        raise ValueError("Please enter a topic.")
    if content_type not in CONTENT_TYPES:
        raise ValueError(f"Unsupported content type: {content_type}")
    if tone not in TONES:
        raise ValueError(f"Unsupported tone: {tone}")
    extra = (additional_instructions or "").strip()
    if content_type == "Blog Post":
        structure = (
            "Write a useful, coherent blog post with: an engaging title; an introduction; "
            "descriptive main headings and subheadings; detailed body paragraphs; and a conclusion. "
            "Use Markdown headings. Avoid unsupported factual claims."
        )
    else:
        structure = (
            "Write one concise, attractive social media caption. Start with a strong hook, "
            "use relevant emojis only where appropriate, add relevant hashtags, and include "
            "a natural call to action where appropriate."
        )
    return (
        f"You are a skilled content writer. Create original, contextually relevant content.\n"
        f"Content type: {content_type}\nTone: {tone}\nTopic: {topic}\n"
        f"Requirements: {structure}\nAdditional instructions: {extra or 'None'}\n"
        "Return only the finished content, with no explanation about the prompt."
    )
