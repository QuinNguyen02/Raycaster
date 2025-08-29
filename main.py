#!/usr/bin/env python3
"""
Ray Casting Game - Main Entry Point
Based on the development plan for a 2.5D first-person ray casting game.
"""

import pygame
import sys
from game import Game

def main():
    """Main entry point for the raycaster game."""
    pygame.init()
    
    try:
        game = Game()
        game.run()
    except KeyboardInterrupt:
        print("\nGame interrupted by user")
    except Exception as e:
        print(f"An error occurred: {e}")
        raise
    finally:
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    main()
