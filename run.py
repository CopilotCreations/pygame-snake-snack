#!/usr/bin/env python3
"""
Snake Game - Entry Point

A classic Snake arcade game built with Pygame.
Run this file to start the game.

Controls:
    - Arrow keys or WASD to move
    - R to restart after game over
    - ESC to quit
"""

import sys


def main() -> int:
    """Main entry point for the Snake game.
    
    Returns:
        Exit code (0 for success, 1 for error).
    """
    try:
        from src.game import Game
    except ImportError as e:
        print(f"Error: Failed to import game module: {e}")
        print("Please ensure you are running from the project root directory.")
        return 1
    
    try:
        game = Game()
        final_score = game.run()
        print(f"Thanks for playing! Final score: {final_score}")
        return 0
    except Exception as e:
        print(f"Error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
