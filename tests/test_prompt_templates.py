import pytest
from prompt_templates import build_prompt

def test_blog_prompt_has_structure():
    prompt = build_prompt("AI education", "Blog Post", "Professional")
    assert "engaging title" in prompt and "conclusion" in prompt

def test_caption_prompt_has_social_elements():
    prompt = build_prompt("Python", "Social Media Caption", "Friendly")
    assert "hashtags" in prompt and "hook" in prompt

def test_additional_instructions_included():
    assert "For beginners" in build_prompt("Python", "Blog Post", "Friendly", "For beginners")

def test_invalid_tone_rejected():
    with pytest.raises(ValueError, match="Unsupported tone"):
        build_prompt("Python", "Blog Post", "Angry")
