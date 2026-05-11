import json
import sys
from typing import List, Tuple

from board import Board
from words import WordManager
from hints import HintManager
from game import StrandsGame
from ui import render_game_state, parse_input, get_user_action


def load_themes(filepath: str = "data/themes.json") -> dict:
    with open(filepath, "r") as f:
        return json.load(f)


def choose_category(themes: dict) -> str:
    categories = list(themes.keys())
    print("Available categories:")
    for i, category in enumerate(categories, 1):
        print(f"  {i}. {category}")
    
    while True:
        choice = input("Choose a category (number): ").strip()
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(categories):
                return categories[idx]
            else:
                print("Invalid choice. Try again.")
        except ValueError:
            print("Please enter a number.")


def main():
    themes = load_themes()
    category = choose_category(themes)
    
    game = StrandsGame()
    game.start_new_game(category)
    
    print("\n" + "=" * 40)
    print("New game started!")
    print(f"Category: {category}")
    print("=" * 40 + "\n")
    
    while not game.check_win_condition():
        print(render_game_state(game))
        print("\nEnter positions (e.g., '0,0 0,1 0,2') or command:")
        print("  'hint' - Unlock a hint (after 3 non-theme words)")
        print("  'quit' - Exit game")
        
        action = get_user_action().lower()
        
        if action == "quit":
            print("Thanks for playing!")
            return
        
        if action == "hint":
            if game.hint_manager.can_unlock_hint():
                hint = game.hint_manager.unlock_hint()
                print(f"\n*** HINT: {hint} ***\n")
            else:
                print(f"\nNeed to find {3 - game.hint_manager.non_theme_count} more non-theme words for a hint.\n")
            continue
        
        path = parse_input(action)
        if path is None:
            print("Invalid input. Use format: row,col row,col ...")
            continue
        
        result = game.make_move(path)
        print(f"\n{result['message']}\n")
    
    print(render_game_state(game))
    print("\n" + "=" * 40)
    print("YOU WIN! All words found!")
    print("=" * 40)


if __name__ == "__main__":
    main()
