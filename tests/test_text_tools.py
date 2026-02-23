import pytest

from obs import normalize_whitespace, summarize_lines


def test_normalize_whitespace_collapses_and_trims():
    assert normalize_whitespace("  hello\t\nworld   ") == "hello world"


def test_summarize_lines_returns_non_empty_lines_only():
    text = "\nfirst\n\n second \n"
    assert summarize_lines(text) == "first\nsecond"


def test_summarize_lines_truncates_with_ellipsis():
    text = "a\nb\nc\nd"
    assert summarize_lines(text, max_lines=2) == "a\nb\n..."


def test_summarize_lines_validates_max_lines():
    with pytest.raises(ValueError, match=">= 1"):
        summarize_lines("a", max_lines=0)
