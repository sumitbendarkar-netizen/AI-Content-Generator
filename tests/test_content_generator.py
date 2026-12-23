import pytest
from unittest.mock import Mock
from content_generator import ContentGenerator, ContentGenerationError, count_words, count_characters

def fake_client(text="Generated text"):
    client = Mock()
    client.chat.completions.create.return_value.choices = [Mock(message=Mock(content=text))]
    return client

def test_blog_generation_calls_ai():
    client = fake_client("# Blog\nUseful content")
    result = ContentGenerator(api_key="test", client=client).generate("AI in education", "Blog Post", "Professional")
    assert result.startswith("# Blog")
    client.chat.completions.create.assert_called_once()

def test_caption_generation_calls_ai():
    client = fake_client("Learn Python today! #Python")
    result = ContentGenerator(api_key="test", client=client).generate("Python", "Social Media Caption", "Friendly")
    assert "#Python" in result

def test_empty_topic_rejected():
    with pytest.raises(ValueError, match="topic"):
        ContentGenerator(api_key="test", client=fake_client()).generate("  ", "Blog Post", "Friendly")

def test_invalid_content_type_rejected():
    with pytest.raises(ValueError, match="Unsupported content type"):
        ContentGenerator(api_key="test", client=fake_client()).generate("Topic", "Video", "Friendly")

def test_tone_is_in_prompt():
    client = fake_client()
    ContentGenerator(api_key="test", client=client).generate("Topic", "Blog Post", "Persuasive")
    assert "Tone: Persuasive" in client.chat.completions.create.call_args.kwargs["messages"][0]["content"]

def test_word_count():
    assert count_words("one two\nthree") == 3

def test_character_count():
    assert count_characters("A b!") == 4

def test_refinement():
    client = fake_client("Improved version")
    result = ContentGenerator(api_key="test", client=client).refine("Old version", "Make concise")
    assert result == "Improved version"
    assert "Make concise" in client.chat.completions.create.call_args.kwargs["messages"][0]["content"]

def test_missing_api_key_is_handled():
    with pytest.raises(ContentGenerationError, match="API key is missing"):
        ContentGenerator(api_key="", client=None).generate("Topic", "Blog Post", "Friendly")

def test_api_failure_is_handled():
    client = Mock()
    client.chat.completions.create.side_effect = Exception("connection timeout")
    with pytest.raises(ContentGenerationError, match="network error"):
        ContentGenerator(api_key="test", client=client).generate("Topic", "Blog Post", "Friendly")
