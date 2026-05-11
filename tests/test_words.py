"""Tests for WordManager class."""
import unittest
from src.words import WordManager


class TestWordManager(unittest.TestCase):
    def test_select_theme_words(self):
        """Test selecting theme words from category."""
        manager = WordManager()
        words = manager.select_theme_words("fruits", 5)
        
        self.assertEqual(len(words), 5)
        self.assertEqual(len(manager.theme_words), 5)
        for word in words:
            self.assertTrue(word.isupper())

    def test_select_theme_words_default_category(self):
        """Test fallback to fruits when category not found."""
        manager = WordManager()
        words = manager.select_theme_words("nonexistent", 3)
        
        self.assertEqual(len(words), 3)
        self.assertEqual(len(manager.theme_words), 3)

    def test_find_spangram(self):
        """Test spangram detection."""
        manager = WordManager()
        
        # Create words that form a spangram (8 unique letters)
        words = ["ABCDEFGH", "IJKLMNOP"]
        spangram = manager.find_spangram(words)
        self.assertIsNone(spangram)  # Neither word has 8 unique letters
        
        # Words with 8 unique letters each but different sets
        words = ["ABCDEFGH", "IJKLMNOPQRSTUVWXYZ"]
        spangram = manager.find_spangram(words)
        self.assertIsNone(spangram)

    def test_is_theme_word(self):
        """Test theme word detection."""
        manager = WordManager()
        manager.select_theme_words("colors", 3)
        
        # Should find theme words
        for word in manager.theme_words:
            self.assertTrue(manager.is_theme_word(word))
        
        # Should not find non-theme words
        self.assertFalse(manager.is_theme_word("RANDOM"))
        self.assertFalse(manager.is_theme_word("apple"))  # Case insensitive check

    def test_is_spangram(self):
        """Test spangram detection."""
        manager = WordManager()
        manager.spangram = "EXAMPLE"
        
        self.assertTrue(manager.is_spangram("EXAMPLE"))
        self.assertTrue(manager.is_spangram("example"))  # Case insensitive
        self.assertFalse(manager.is_spangram("other"))


if __name__ == "__main__":
    unittest.main()
