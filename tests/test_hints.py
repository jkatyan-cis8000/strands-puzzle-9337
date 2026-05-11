"""Tests for HintManager class."""
import pytest
from src.hints import HintManager


class TestHintManager:
    def test_initial_state(self):
        """Test initial hint state."""
        manager = HintManager()
        assert manager.non_theme_count == 0
        assert len(manager.found_non_theme_words) == 0

    def test_register_non_theme_word(self):
        """Test registering non-theme words."""
        manager = HintManager()
        
        assert manager.register_non_theme_word("APPLE") is False
        assert manager.non_theme_count == 1
        
        assert manager.register_non_theme_word("BANANA") is False
        assert manager.non_theme_count == 2
        
        assert manager.register_non_theme_word("CHERRY") is True
        assert manager.non_theme_count == 3

    def test_duplicate_words(self):
        """Test that duplicate words don't count toward hint unlock."""
        manager = HintManager()
        
        assert manager.register_non_theme_word("APPLE") is False
        assert manager.register_non_theme_word("APPLE") is False
        assert manager.non_theme_count == 1

    def test_can_unlock_hint(self):
        """Test can_unlock_hint method."""
        manager = HintManager()
        
        assert manager.can_unlock_hint() is False
        
        manager.register_non_theme_word("APPLE")
        assert manager.can_unlock_hint() is False
        
        manager.register_non_theme_word("BANANA")
        assert manager.can_unlock_hint() is False
        
        manager.register_non_theme_word("CHERRY")
        assert manager.can_unlock_hint() is True

    def test_unlock_hint(self):
        """Test unlocking hints."""
        manager = HintManager()
        
        hint = manager.unlock_hint("colors")
        assert "primary" in hint.lower()
        
        generic_hint = manager.unlock_hint()
        assert "span" in generic_hint.lower()


if __name__ == "__main__":
    pytest.main()
