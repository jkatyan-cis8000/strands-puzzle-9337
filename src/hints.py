from typing import Set

class HintManager:
    """Hint tracking with non-theme word counting."""
    
    HINTS_REQUIRED = 3
    
    def __init__(self) -> None:
        self.non_theme_count: int = 0
        self.found_non_theme_words: Set[str] = set()
        self.hints: dict[str, str] = {
            "fruits": "Think about sweet, edible fruits with seeds or pits",
            "animals": "Think about common mammals and pets",
            "colors": "Think about primary and secondary colors",
            "sports": "Think about ball games played worldwide",
            "countries": "Think about countries with interesting food or culture",
        }
        self.category_hints: dict[str, str] = {}
    
    def register_non_theme_word(self, word: str) -> bool:
        """Track hints earned. Returns True if hint unlocked."""
        word_upper = word.upper()
        if word_upper in self.found_non_theme_words:
            return False
        
        self.found_non_theme_words.add(word_upper)
        self.non_theme_count += 1
        return self.non_theme_count == self.HINTS_REQUIRED
    
    def can_unlock_hint(self) -> bool:
        """Check if 3 non-theme words found."""
        return self.non_theme_count >= self.HINTS_REQUIRED
    
    def unlock_hint(self, category: str = "") -> str:
        """Return hint text."""
        if category and category.lower() in self.hints:
            return self.hints[category.lower()]
        return "Look for words that span across all columns!"
