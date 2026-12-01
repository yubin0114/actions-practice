# test_story.py
from math_story import math_story


def test_story_length():
    s = math_story("철수", 3, 4)
    assert len(s) >= 10


def test_story_content():
    s = math_story("영희", 2, 5)
    assert "영희" in s
    assert "2" in s
    assert "5" in s


def test_story_trim():
    s = math_story("민수", 1, 1)
    assert s == s.strip()
