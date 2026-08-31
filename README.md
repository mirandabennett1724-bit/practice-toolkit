# practice-toolkit

Small collection of text utility functions in Python, used as a practice
project for learning the GitHub pull request workflow.

## Functions

- `is_palindrome(text)` — returns `True` if `text` reads the same forwards
  and backwards, ignoring case, spaces, and punctuation.
- `reverse_words(text)` — reverses the order of words in a sentence.
- `count_vowels(text)` — counts the number of vowels in a string.

## Usage

```python
from textkit import is_palindrome, reverse_words, count_vowels

is_palindrome("A man, a plan, a canal: Panama")  # True
reverse_words("hello world")                     # "world hello"
count_vowels("hello world")                      # 3
```

## Running tests

```bash
python -m unittest discover
```
