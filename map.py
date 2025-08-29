"""
Map representation and management for the raycaster game.
Following the plan's map design with integer grid and distinct ID ranges.
"""

import pygame
import os
from settings import *

class Map:
    """
    Handles the game map representation using a 2D integer grid.
    ID ranges as per plan:
    - 0: Empty space
    - 1: Wall
    - D: Doors (future implementation)
    - 10-19: Pickups/Items (future implementation) 
    - E: Enemies (future implementation)
    """
    
    def __init__(self, player, level_file="levels/level1.txt"):
        self.player = player
        self.world_map = []
        self.TILE_SIZE = 64
        self.load_map(level_file)
        
        # Game state variables
        self.has_key = False
        
        # Enemy system - Single enemy
        self.enemies = [
            {'x': 3, 'y': 3, 'dx': 1, 'dy': 0, 'timer': 0},   # Single enemy that moves
        ]
        
    def get_tile(self, x, y):
        """Get the tile value at world coordinates."""
        # Convert world coordinates to grid coordinates
        grid_x = int(x)
        grid_y = int(y)
        
        # Check bounds
        if (0 <= grid_y < len(self.world_map) and 
            0 <= grid_x < len(self.world_map[0])):
            return self.world_map[grid_y][grid_x]
        return 1  # Return wall if out of bounds
    
    def is_wall(self, x, y):
        """Check if a position contains a wall."""
        return self.get_tile(x, y) == 1
    
    def check_key_pickup(self, x, y):
        """Check if player picks up a key."""
        grid_x = int(x)
        grid_y = int(y)
        
        if (0 <= grid_y < len(self.world_map) and 
            0 <= grid_x < len(self.world_map[0])):
            if self.world_map[grid_y][grid_x] == 2:  # Key
                self.world_map[grid_y][grid_x] = 0  # Remove key
                self.has_key = True
                print("Key collected!")
                return True
        return False
    
    def check_door_exit(self, x, y):
        """Check if player can exit through door."""
        grid_x = int(x)
        grid_y = int(y)
        
        if (0 <= grid_y < len(self.world_map) and 
            0 <= grid_x < len(self.world_map[0])):
            if self.world_map[grid_y][grid_x] == 3:  # Door
                if self.has_key:
                    print("You win! Exiting through the door!")
                    return True
                else:
                    print("You need a key to open this door!")
        return False
        
    def load_map(self, level_file):
        """Load map from a text file."""
        if os.path.exists(level_file):
            with open(level_file, 'r') as f:
                for line in f:
                    row = []
                    for char in line.strip():
                        if char.isdigit():
                            row.append(int(char))
                        elif char == 'K':  # Key
                            row.append(2)  # Use 2 for key
                        elif char == 'D':  # Door
                            row.append(3)  # Use 3 for door
                        elif char in ['1', '0']:
                            row.append(int(char))
                    if row:  # Only add non-empty rows
                        self.world_map.append(row)
            print(f"Loaded map from {level_file}")
        else:
            # Fallback map if file doesn't exist
            print(f"Map file {level_file} not found, using fallback map")
            self.world_map = [
                [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
                [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
            ]
            
    def find_spawn_position(self):
        """Find a good spawn position (empty space near the center)."""
        # Look for empty spaces starting from center
        center_x, center_y = MAP_WIDTH // 2, MAP_HEIGHT // 2
        
        # Check a 5x5 area around center
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                x, y = center_x + dx, center_y + dy
                if 0 <= x < MAP_WIDTH and 0 <= y < MAP_HEIGHT:
                    if not self.is_wall(x, y):
                        # Convert to pixel coordinates and center in tile
                        spawn_x = x * TILE_SIZE + TILE_SIZE // 2
                        spawn_y = y * TILE_SIZE + TILE_SIZE // 2
                        print(f"Found spawn at map ({x}, {y}) = pixel ({spawn_x}, {spawn_y})")
                        return spawn_x, spawn_y
        
        # Fallback to a safe position
        return 2 * TILE_SIZE, 2 * TILE_SIZE
        
    def get_tile(self, x, y):
        """Get the tile value at the given coordinates."""
        if 0 <= x < MAP_WIDTH and 0 <= y < MAP_HEIGHT:
            return self.world_map[y][x]
        return 1  # Return wall if out of bounds
    
    def is_wall(self, x, y):
        """Check if the given coordinates contain a wall."""
        tile = self.get_tile(x, y)
        if tile == 1:  # Regular wall
            return True
        elif tile == 3:  # Door - only block if no key
            return not self.has_key
        return False  # Empty space, key, or unlocked door
    
    def is_valid_position(self, x, y):
        """Check if the given pixel coordinates are in a valid (non-wall) position."""
        # Convert pixel coordinates to map coordinates
        map_x = int(x // TILE_SIZE)
        map_y = int(y // TILE_SIZE)
        return not self.is_wall(map_x, map_y)
    
    def draw_2d_map(self, screen, player):
        """Draw a 2D top-down view of the map permanently in top-left corner."""
        # Map display settings - Made bigger for better visibility
        map_scale = 6  # Doubled from 3 to 6 for bigger minimap
        map_offset_x = 10
        map_offset_y = 10
        
        # Draw background for minimap
        map_bg_width = MAP_WIDTH * map_scale + 4
        map_bg_height = MAP_HEIGHT * map_scale + 4
        pygame.draw.rect(screen, BLACK, (map_offset_x - 2, map_offset_y - 2, map_bg_width, map_bg_height))
        pygame.draw.rect(screen, WHITE, (map_offset_x - 1, map_offset_y - 1, map_bg_width - 2, map_bg_height - 2), 1)
        
        # Draw map tiles
        for y in range(MAP_HEIGHT):
            for x in range(MAP_WIDTH):
                rect_x = map_offset_x + x * map_scale
                rect_y = map_offset_y + y * map_scale
                
                # Choose color based on tile type
                if self.world_map[y][x] == 1:
                    color = WHITE
                elif self.world_map[y][x] == 2:  # Key
                    color = (255, 255, 0)  # Yellow
                elif self.world_map[y][x] == 3:  # Door
                    color = (0, 128, 0) if self.has_key else (128, 0, 0)  # Green if has key, red if not
                else:
                    color = DARK_GRAY
                
                pygame.draw.rect(screen, color, (rect_x, rect_y, map_scale, map_scale))
        
        # Draw player position
        player_map_x = int(player.x // TILE_SIZE)
        player_map_y = int(player.y // TILE_SIZE)
        player_screen_x = map_offset_x + player_map_x * map_scale + map_scale // 2
        player_screen_y = map_offset_y + player_map_y * map_scale + map_scale // 2
        
        # Draw enemies as red dots
        self.draw_enemies(screen, map_offset_x, map_offset_y, map_scale)
        
        # Draw player as green dot (bigger for larger minimap)
        pygame.draw.circle(screen, GREEN, (player_screen_x, player_screen_y), 4)
        
        # Draw player direction (longer for larger minimap)
        direction_length = 12
        end_x = player_screen_x + int(player.dx * direction_length)
        end_y = player_screen_y + int(player.dy * direction_length)
        pygame.draw.line(screen, GREEN, (player_screen_x, player_screen_y), (end_x, end_y), 2)
    
    def draw_enemies(self, screen, map_offset_x, map_offset_y, map_scale):
        """Draw enemies as red squares on the minimap."""
        for enemy in self.enemies:
            enemy_x, enemy_y = enemy['x'], enemy['y']
            # Only draw if enemy position is valid (not in a wall)
            if not self.is_wall(enemy_x, enemy_y):
                enemy_screen_x = map_offset_x + enemy_x * map_scale
                enemy_screen_y = map_offset_y + enemy_y * map_scale
                pygame.draw.rect(screen, RED, (enemy_screen_x, enemy_screen_y, map_scale, map_scale))
    
    def update_enemies(self):
        """Update enemy positions with more intelligent movement."""
        for enemy in self.enemies:
            enemy['timer'] += 1
            
            # Move every 30 frames (about half second at 60 FPS) - faster movement
            if enemy['timer'] >= 30:
                enemy['timer'] = 0
                
                # Calculate next position
                next_x = enemy['x'] + enemy['dx']
                next_y = enemy['y'] + enemy['dy']
                
                # Check if next position is valid (not a wall and within bounds)
                if (0 <= next_x < MAP_WIDTH and 0 <= next_y < MAP_HEIGHT and 
                    not self.is_wall(next_x, next_y)):
                    # Move to next position
                    enemy['x'] = next_x
                    enemy['y'] = next_y
                else:
                    # Hit a wall or boundary, change direction intelligently
                    import random
                    # Try to find a valid direction
                    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
                    random.shuffle(directions)
                    
                    for dx, dy in directions:
                        test_x = enemy['x'] + dx
                        test_y = enemy['y'] + dy
                        if (0 <= test_x < MAP_WIDTH and 0 <= test_y < MAP_HEIGHT and 
                            not self.is_wall(test_x, test_y)):
                            enemy['dx'], enemy['dy'] = dx, dy
                            break
