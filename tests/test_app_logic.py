from content_generator import count_words, count_characters

def test_empty_metrics():
    assert count_words("") == 0
    assert count_characters("") == 0

def test_metrics_handle_none():
    assert count_words(None) == 0
    assert count_characters(None) == 0
