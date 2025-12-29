import unittest
from morsecode import to_morse


class TestMorseCode(unittest.TestCase):
    def test_basic_word(self):
        self.assertEqual(to_morse("SOS"), "... --- ...")

    def test_sentence_with_space(self):
        self.assertEqual(to_morse("HELLO WORLD"), ".... . .-.. .-.. --- / .-- --- .-. .-.. -..")

    def test_space_becomes_slash(self):
        self.assertEqual(to_morse("A B"), ".- / -...")

    def test_numbers(self):
        self.assertEqual(to_morse("2024"), "..--- ----- ..--- ....-")

    def test_unknown_characters_become_question_mark(self):
        self.assertEqual(to_morse("HELLO!"), ".... . .-.. .-.. --- ?")

    def test_double_space(self):
        self.assertEqual(to_morse("HI  THERE"), ".... .. / / - .... . .-. .")


if __name__ == '__main__':
    unittest.main()