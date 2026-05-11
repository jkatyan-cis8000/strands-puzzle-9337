from typing import List, Optional
import random

class WordManager:
    """Theme word selection, spangram detection, word validation."""
    
    def __init__(self) -> None:
        self.theme_words: List[str] = []
        self.spangram: str = ""
    
    def select_theme_words(self, category: str, num_words: int) -> List[str]:
        """Select theme words from category."""
        category_words: dict[str, list[str]] = {
            "fruits": ["APPLE", "BANANA", "CHERRY", "DATE", "GRAPE", "LEMON", "MANGO", "PEAR", "PLUM", "TANGERINE"],
            "animals": ["CAT", "DOG", "ELEPHANT", "FISH", "GOAT", "LION", "MONKEY", "OWL", "RABBIT", "TIGER"],
            "colors": ["BLACK", "BLUE", "CYAN", "GOLD", "GRAY", "GREEN", "ORANGE", "PINK", "RED", "YELLOW"],
            "sports": ["BASEBALL", "BASKETBALL", "CRICKET", "FOOTBALL", "GOLF", "HOCKEY", "RUGBY", "SOCCER", "TENNIS", "VOLLEYBALL"],
            "countries": ["ARGENTINA", "BRAZIL", "CANADA", "CHINA", "FRANCE", "GERMANY", "INDIA", "JAPAN", "MEXICO", "SPAIN"],
        }
        
        words = category_words.get(category.lower(), [])
        if len(words) < num_words:
            words = category_words["fruits"]
        
        selected = random.sample(words, num_words)
        self.theme_words = [w.upper() for w in selected]
        return self.theme_words
    
    def find_spangram(self, words: List[str]) -> Optional[str]:
        """Find spangram - word using all 8 columns."""
        all_letters = set()
        for word in words:
            for letter in word:
                all_letters.add(letter)
        
        for word in words:
            word_letters = set(word)
            if len(word_letters) == 8 and word_letters == all_letters:
                self.spangram = word
                return word
        
        return None
    
    def is_theme_word(self, word: str) -> bool:
        """Check if word is a theme word."""
        return word.upper() in [w.upper() for w in self.theme_words]
    
    def is_spangram(self, word: str) -> bool:
        """Check if word is the spangram."""
        return word.upper() == self.spangram.upper()
