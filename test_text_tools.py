from text_tools import word_count

def test_counts_words():
  assert word_count("hello world") == 2

def test_ignores_extra_spaces():
  assert word_count(" one two ") == 2

def test_char_count():
  assert char_count("hello") == 5
