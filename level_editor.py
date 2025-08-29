#!/usr/bin/env python3
"""
Simple level editor for the raycaster game.
Click to toggle between wall (1) and empty space (0).
"""

import pygame
import sys
import os

# Constants
GRID_SIZE = 16
CELL_SIZE = 30
WINDOW_WIDTH = GRID_SIZE * CELL_SIZE + 200
WINDOW_HEIGHT = GRID_SIZE * CELL_SIZE + 100

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Raycaster Level Editor")
    font = pygame.font.Font(None, 24)
    
    # Initialize grid (start with empty level)
    grid = [[0 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
    
    # Make border walls
    for i in range(GRID_SIZE):
        grid[0][i] = 1  # Top border
        grid[GRID_SIZE-1][i] = 1  # Bottom border
        grid[i][0] = 1  # Left border
        grid[i][GRID_SIZE-1] = 1  # Right border
    
    clock = pygame.time.Clock()
    running = True
    
    print("Level Editor Controls:")
    print("- Left click: Toggle wall/empty")
    print("- S: Save level")
    print("- L: Load level")
    print("- C: Clear level")
    print("- ESC: Exit")
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_s:
                    save_level(grid)
                elif event.key == pygame.K_l:
                    grid = load_level()
                elif event.key == pygame.K_c:
                    grid = clear_level()
                    
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    mouse_x, mouse_y = event.pos
                    grid_x = mouse_x // CELL_SIZE
                    grid_y = mouse_y // CELL_SIZE
                    
                    if 0 <= grid_x < GRID_SIZE and 0 <= grid_y < GRID_SIZE:
                        # Toggle between wall and empty
                        grid[grid_y][grid_x] = 1 - grid[grid_y][grid_x]
        
        # Draw
        screen.fill(GRAY)
        
        # Draw grid
        for y in range(GRID_SIZE):
            for x in range(GRID_SIZE):
                rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                
                if grid[y][x] == 1:
                    pygame.draw.rect(screen, BLACK, rect)
                else:
                    pygame.draw.rect(screen, WHITE, rect)
                
                pygame.draw.rect(screen, GRAY, rect, 1)
        
        # Draw instructions
        instructions = [
            "Left Click: Toggle Wall/Empty",
            "S: Save Level",
            "L: Load Level", 
            "C: Clear Level",
            "ESC: Exit"
        ]
        
        for i, instruction in enumerate(instructions):
            text = font.render(instruction, True, BLACK)
            screen.blit(text, (GRID_SIZE * CELL_SIZE + 10, 20 + i * 25))
        
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()

def save_level(grid):
    """Save the current level to a file."""
    filename = input("Enter filename (without .txt): ")
    if not filename:
        filename = "custom_level"
    
    filepath = f"levels/{filename}.txt"
    os.makedirs("levels", exist_ok=True)
    
    with open(filepath, 'w') as f:
        for row in grid:
            f.write(''.join(map(str, row)) + '\n')
    
    print(f"Level saved as {filepath}")

def load_level():
    """Load a level from file."""
    filename = input("Enter filename to load (without .txt): ")
    if not filename:
        filename = "level1"
    
    filepath = f"levels/{filename}.txt"
    
    if os.path.exists(filepath):
        grid = []
        with open(filepath, 'r') as f:
            for line in f:
                row = [int(char) for char in line.strip() if char.isdigit()]
                if len(row) == GRID_SIZE:
                    grid.append(row)
        
        if len(grid) == GRID_SIZE:
            print(f"Loaded level from {filepath}")
            return grid
        else:
            print(f"Invalid level format in {filepath}")
    else:
        print(f"File {filepath} not found")
    
    return clear_level()

def clear_level():
    """Create a new empty level with border walls."""
    grid = [[0 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
    
    # Make border walls
    for i in range(GRID_SIZE):
        grid[0][i] = 1  # Top border
        grid[GRID_SIZE-1][i] = 1  # Bottom border
        grid[i][0] = 1  # Left border
        grid[i][GRID_SIZE-1] = 1  # Right border
    
    print("Level cleared")
    return grid

if __name__ == "__main__":
    main()
