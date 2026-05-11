from typing import List, Tuple, Set

Position = Tuple[int, int]
Path = List[Position]


class Board:
    def __init__(self):
        self.grid: List[List[str]] = [["" for _ in range(8)] for _ in range(6)]
    
    def fill_grid(self, letters: str) -> None:
        letters = letters.upper()
        idx = 0
        for row in range(6):
            for col in range(8):
                if idx < len(letters):
                    self.grid[row][col] = letters[idx]
                    idx += 1
    
    def get_letter(self, row: int, col: int) -> str:
        if 0 <= row < 6 and 0 <= col < 8:
            return self.grid[row][col]
        return ""
    
    def is_valid_path(self, path: Path) -> bool:
        if not path:
            return False
        
        for row, col in path:
            if not (0 <= row < 6 and 0 <= col < 8):
                return False
        
        if len(path) != len(set(path)):
            return False
        
        for i in range(1, len(path)):
            prev_row, prev_col = path[i - 1]
            curr_row, curr_col = path[i]
            row_diff = abs(curr_row - prev_row)
            col_diff = abs(curr_col - prev_col)
            if row_diff > 1 or col_diff > 1:
                return False
        
        return True
