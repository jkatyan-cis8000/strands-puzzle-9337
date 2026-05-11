# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

- `src/game.py`: Main game controller, manages game state, turn handling, win condition
- `src/board.py`: 6x8 grid management, letter placement, path validation
- `src/words.py`: Word dictionary, theme word selection, spangram logic
- `src/ui.py`: Terminal rendering, user input parsing, interactive display
- `src/hints.py`: Hint system, non-theme word tracking, hint unlock logic
- `src/strands.py`: Entry point, orchestrates all components

## Interfaces

- **board.py** exposes:
  - `Board` class with `grid: List[List[str]]` (6 rows x 8 cols)
  - `is_valid_path(path: List[Tuple[int, int]]) -> bool` - validates moves
  - `get_letter(row: int, col: int) -> str` - retrieves letter
  - `fill_grid(letters: str)` - populates board with letters

- **words.py** exposes:
  - `WordManager` class with `theme_words: List[str]`, `spangram: str`
  - `select_theme_words(category: str, num_words: int) -> List[str]`
  - `find_spangram(words: List[str]) -> str | None`
  - `is_theme_word(word: str) -> bool`
  - `is_spangram(word: str) -> bool`

- **hints.py** exposes:
  - `HintManager` class with `non_theme_count: int`
  - `register_non_theme_word(word: str) -> bool` - tracks hints earned
  - `can_unlock_hint() -> bool` - checks if 3 non-theme words found
  - `unlock_hint() -> str` - returns hint text

- **ui.py** exposes:
  - `render_board(board: Board, found_words: Set[str]) -> str`
  - `render_game_state(game: Game) -> str`
  - `parse_input(input_str: str) -> List[Tuple[int, int]] | None`
  - `get_user_action() -> str`

- **game.py** exposes:
  - `StrandsGame` class with full game state
  - `start_new_game(category: str) -> None`
  - `make_move(path: List[Tuple[int, int]]) -> GameResult`
  - `check_win_condition() -> bool`
  - `get_found_words() -> List[str]`

## Shared Data Structures

```python
Position = Tuple[int, int]  # (row, col) 0-indexed
Path = List[Position]       # Sequence of positions forming a word
WordStatus = Enum("WordStatus", ["FOUND", "SPANGRAM", "PARTIAL", "INVALID"])
GameResult = Dict[str, Any]  # Contains: status, found_words, message
```

## External Dependencies

- Python 3.10+ (type hints, no external deps needed)
- Standard library only: `random`, `enum`, `typing`, `json`
- No pip dependencies required
