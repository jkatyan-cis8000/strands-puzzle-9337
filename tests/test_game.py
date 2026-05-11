"""Tests for StrandsGame class."""
import pytest
from src.game import StrandsGame, Path


class TestStrandsGame:
    def test_initial_state(self):
        """Test initial game state."""
        game = StrandsGame()
        assert game.game_active is False
        assert game.category == ""
        assert len(game.found_words) == 0

    def test_start_new_game(self, monkeypatch):
        """Test starting a new game."""
        import random
        
        def mock_shuffle(items):
            pass
        
        monkeypatch.setattr(random, "shuffle", mock_shuffle)
        
        game = StrandsGame()
        game.start_new_game("fruits")
        
        assert game.game_active is True
        assert game.category == "fruits"
        assert len(game.word_manager.theme_words) == 4
        assert len(game.board.grid) == 6
        assert len(game.board.grid[0]) == 8

    def test_make_move_found_word(self, monkeypatch):
        """Test making a move that finds a word."""
        import random
        
        def mock_shuffle(items):
            pass
        
        monkeypatch.setattr(random, "shuffle", mock_shuffle)
        
        game = StrandsGame()
        game.start_new_game("colors")
        
        game.board.fill_grid("BLACKX" + "Y" * 42)
        
        path: Path = [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5)]
        result = game.make_move(path)
        
        assert result["status"] == "FOUND"
        assert "BLACK" in result["found_words"]

    def test_make_move_invalid_path(self, monkeypatch):
        """Test making an invalid move."""
        import random
        
        def mock_shuffle(items):
            pass
        
        monkeypatch.setattr(random, "shuffle", mock_shuffle)
        
        game = StrandsGame()
        game.start_new_game("colors")
        
        path: Path = [(0, 0), (0, 2)]
        result = game.make_move(path)
        
        assert result["status"] == "INVALID"

    def test_make_move_duplicate_word(self, monkeypatch):
        """Test making a duplicate move."""
        import random
        
        def mock_shuffle(items):
            pass
        
        monkeypatch.setattr(random, "shuffle", mock_shuffle)
        
        game = StrandsGame()
        game.start_new_game("colors")
        
        game.board.fill_grid("BLUEXX" + "Y" * 42)
        path: Path = [(0, 0), (0, 1), (0, 2), (0, 3)]
        
        game.make_move(path)
        result = game.make_move(path)
        
        assert result["status"] == "DUPLICATE"

    def test_check_win_condition(self):
        """Test win condition check."""
        game = StrandsGame()
        game.found_words = {"APPLE", "BANANA"}
        game.word_manager.theme_words = ["APPLE", "BANANA", "CHERRY"]
        
        assert game.check_win_condition() is False
        
        game.found_words.add("CHERRY")
        assert game.check_win_condition() is True

    def test_get_found_words(self):
        """Test getting found words list."""
        game = StrandsGame()
        game.found_words = {"APPLE", "BANANA"}
        
        words = game.get_found_words()
        assert len(words) == 2
        assert "APPLE" in words
        assert "BANANA" in words


if __name__ == "__main__":
    pytest.main()
