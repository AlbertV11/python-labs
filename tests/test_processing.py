from core import count_words, process_data


def test_process_data():
    assert process_data("example") == "EXAMPLE"


def test_count_words():
    assert count_words("hello world") == 2
    assert count_words("") == 0
