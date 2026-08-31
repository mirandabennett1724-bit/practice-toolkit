import unittest

from textkit import is_palindrome, reverse_words, count_vowels


class TestIsPalindrome(unittest.TestCase):
    def test_simple_palindrome(self):
        self.assertTrue(is_palindrome("racecar"))

    def test_with_punctuation_and_case(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))

    def test_not_a_palindrome(self):
        self.assertFalse(is_palindrome("hello"))


class TestReverseWords(unittest.TestCase):
    def test_simple_sentence(self):
        self.assertEqual(reverse_words("hello world"), "world hello")

    def test_single_word(self):
        self.assertEqual(reverse_words("hello"), "hello")


class TestCountVowels(unittest.TestCase):
    def test_mixed_case(self):
        self.assertEqual(count_vowels("Hello World"), 3)

    def test_all_consonants(self):
        self.assertEqual(count_vowels("rhythm"), 0)

    def test_empty_string(self):
        self.assertEqual(count_vowels(""), 0)

    def test_no_letters(self):
        self.assertEqual(count_vowels("1234!?"), 0)


if __name__ == "__main__":
    unittest.main()
