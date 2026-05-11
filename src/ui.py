from typing import List, Tuple, Set, Dict, Any, Optional
from src.board import Board
from src.game import StrandsGame
from src.words import WordManager


Position = Tuple[int, int]


def render_board(board: Board, found_words: Set[str], spangram: Optional[str] = None) -> str:
    grid = board.grid
    lines = []
    lines.append("=" * 33)
    lines.append("       STRANDS PUZZLE       ")
    lines.append("=" * 33)
    
    for row_idx, row in enumerate(grid):
        line = "| "
        for col_idx, letter in enumerate(row):
            if letter == "":
                line += "   "
            else:
                line += f" {letter} "
            if col_idx < 7:
                line += "|"
        line += " |"
        lines.append(line)
        if row_idx < 5:
            lines.append("|---+---+---+---+---+---+---+---|")
    lines.append("=" * 33)
    
    if found_words:
        lines.append("Found words:")
        for word in sorted(found_words):
            lines.append(f"  - {word}")
    
    if spangram:
        lines.append(f"SPANGRAM: {spangram}")
    
    return "\n".join(lines)


def render_game_state(game: StrandsGame) -> str:
    board_str = render_board(game.board, game.found_words, game.spangram)
    return board_str


def parse_input(input_str: str) -> Optional[List[Position]]:
    try:
        parts = input_str.strip().split()
        if len(parts) < 2:
            return None
        positions = []
        for part in parts:
            if "," not in part:
                return None
            row, col = part.split(",")
            row = int(row.strip())
            col = int(col.strip())
            if not (0 <= row <= 5 and 0 <= col <= 7):
                return None
            positions.append((row, col))
        return positions
    except (ValueError, AttributeError):
        return None


def get_user_action() -> str:
    action = input("> ").strip()
    return action
