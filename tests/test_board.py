"""Tests for Board class."""
import pytest
from src.board import Board, Path


class TestBoard:
    def test_initial_grid_empty(self):
        """Test initial grid is empty."""
        board = Board()
        assert len(board.grid) == 6
        assert len(board.grid[0]) == 8
        for row in board.grid:
            for cell in row:
                assert cell == ""

    def test_fill_grid(self):
        """Test filling grid with letters."""
        board = Board()
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
        board.fill_grid(letters)
        
        assert board.grid[0][0] == "A"
        assert board.grid[0][7] == "H"
        assert board.grid[1][0] == "I"
        assert board.grid[5][7] == "0"

    def test_get_letter_valid(self):
        """Test getting letters from valid positions."""
        board = Board()
        board.fill_grid("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        
        assert board.get_letter(0, 0) == "A"
        assert board.get_letter(0, 7) == "H"
        assert board.get_letter(5, 0) == "Y"
        assert board.get_letter(5, 7) == "Z"

    def test_get_letter_invalid(self):
        """Test getting letters from invalid positions."""
        board = Board()
        assert board.get_letter(-1, 0) == ""
        assert board.get_letter(6, 0) == ""
        assert board.get_letter(0, -1) == ""
        assert board.get_letter(0, 8) == ""

    def test_is_valid_path(self):
        """Test valid paths."""
        board = Board()
        
        valid_path: Path = [(0, 0), (0, 1), (0, 2)]
        assert board.is_valid_path(valid_path)
        
        valid_diagonal: Path = [(0, 0), (1, 1), (2, 2)]
        assert board.is_valid_path(valid_diagonal)

    def test_is_valid_path_invalid(self):
        """Test invalid paths."""
        board = Board()
        
        invalid_out_of_bounds: Path = [(6, 0)]
        assert not board.is_valid_path(invalid_out_of_bounds)
        
        invalid_jump: Path = [(0, 0), (0, 2)]
        assert not board.is_valid_path(invalid_jump)
        
        invalid_repeat: Path = [(0, 0), (0, 1), (0, 0)]
        assert not board.is_valid_path(invalid_repeat)
        
        empty_path: Path = []
        assert not board.is_valid_path(empty_path)


if __name__ == "__main__":
    pytest.main()
