from typing import List, Dict, Set, Any, Optional, Tuple
from src.board import Board, Path
from src.words import WordManager
from src.hints import HintManager

Position = Tuple[int, int]
GameResult = Dict[str, Any]

class StrandsGame:
    """Main game controller, manages game state, turn handling, win condition."""
    
    def __init__(self) -> None:
        self.board: Board = Board()
        self.word_manager: WordManager = WordManager()
        self.hint_manager: HintManager = HintManager()
        self.found_words: Set[str] = set()
        self.game_active: bool = False
        self.category: str = ""
    
    def start_new_game(self, category: str) -> None:
        """Start a new game with given category."""
        self.category = category.lower()
        self.board = Board()
        self.word_manager = WordManager()
        self.hint_manager = HintManager()
        self.found_words = set()
        
        theme_count = 4
        self.word_manager.select_theme_words(category, theme_count)
        
        all_letters = ''.join(self.word_manager.theme_words)
        extra_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        full_letters = all_letters + extra_letters[:48 - len(all_letters)]
        
        import random
        letters_list = list(full_letters)
        random.shuffle(letters_list)
        
        self.board.fill_grid(''.join(letters_list))
        
        self.game_active = True
    
    def make_move(self, path: Path) -> GameResult:
        """Process player move with given path."""
        if not self.game_active:
            return {"status": "GAME_OVER", "found_words": list(self.found_words), "message": "Game not active"}
        
        if not self.board.is_valid_path(path):
            return {"status": "INVALID", "found_words": list(self.found_words), "message": "Invalid path"}
        
        word = ''.join(self.board.get_letter(r, c) for r, c in path)
        word_upper = word.upper()
        
        if word_upper in self.found_words:
            return {"status": "DUPLICATE", "found_words": list(self.found_words), "message": "Word already found"}
        
        if self.word_manager.is_theme_word(word_upper):
            self.found_words.add(word_upper)
            if self.word_manager.is_spangram(word_upper):
                return {
                    "status": "SPANGRAM",
                    "found_words": list(self.found_words),
                    "message": f"Spangram found: {word_upper}!"
                }
            return {
                "status": "FOUND",
                "found_words": list(self.found_words),
                "message": f"Found: {word_upper}"
            }
        
        hint_unlocked = self.hint_manager.register_non_theme_word(word_upper)
        if hint_unlocked:
            return {
                "status": "HINT_UNLOCKED",
                "found_words": list(self.found_words),
                "message": "Hint unlocked!"
            }
        
        return {
            "status": "PARTIAL",
            "found_words": list(self.found_words),
            "message": "Not a theme word"
        }
    
    def check_win_condition(self) -> bool:
        """Check if all theme words found."""
        return len(self.found_words) >= len(self.word_manager.theme_words)
    
    def get_found_words(self) -> List[str]:
        """Get list of found words."""
        return list(self.found_words)
