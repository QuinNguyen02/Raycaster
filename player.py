"""
Player class for the raycaster game.
Handles player position, movement, rotation, and controls.
"""

import pygame
import math
from settings import *

class Player:
    """
    Player class with attributes as specified in the plan:
    - Position (x, y)
    - Direction vector (dx, dy)
    - Field of View (FOV)
    - Movement and rotation speed
    """
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.angle = 0  # Player's facing direction in radians
        
        # Direction vector (calculated from angle)
        self.dx = math.cos(self.angle)
        self.dy = math.sin(self.angle)
        
        # Movement speeds
        self.speed = PLAYER_SPEED
        self.rotation_speed = ROTATION_SPEED
        
    def update(self, game_map):
        """Update player based on keyboard input."""
        keys = pygame.key.get_pressed()
        
        # Store original position for debugging
        old_x, old_y = self.x, self.y
        
        # Calculate new position based on input
        new_x = self.x
        new_y = self.y
        
        # Track which keys are pressed for debugging
        movement_attempted = False
        
        # Forward/backward movement (W/S keys)
        if keys[pygame.K_w]:
            new_x += self.dx * self.speed
            new_y += self.dy * self.speed
            movement_attempted = True
        if keys[pygame.K_s]:
            new_x -= self.dx * self.speed
            new_y -= self.dy * self.speed
            movement_attempted = True
            
        # Strafe left/right (A/D keys) - perpendicular to direction
        if keys[pygame.K_a]:
            new_x -= self.dy * self.speed  # Perpendicular to direction
            new_y += self.dx * self.speed
            movement_attempted = True
        if keys[pygame.K_d]:
            new_x += self.dy * self.speed
            new_y -= self.dx * self.speed
            movement_attempted = True
        
        # Rotation (Arrow keys or Q/E)
        if keys[pygame.K_LEFT] or keys[pygame.K_q]:
            self.angle -= self.rotation_speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_e]:
            self.angle += self.rotation_speed
            
        # Normalize angle to 0-2π range
        self.angle = self.angle % (2 * math.pi)
        
        # Update direction vector
        self.dx = math.cos(self.angle)
        self.dy = math.sin(self.angle)
        
        # Collision detection with smaller margin - only move if new position is valid
        margin = 4  # Reduced margin for smoother movement
        moved = False
        
        # Check X movement
        if abs(new_x - self.x) > 0.1:
            if game_map.is_valid_position(new_x, self.y):
                self.x = new_x
                moved = True
                # Check for key pickup
                game_map.check_key_pickup(self.x, self.y)
        
        # Check Y movement  
        if abs(new_y - self.y) > 0.1:
            if game_map.is_valid_position(self.x, new_y):
                self.y = new_y
                moved = True
                # Check for key pickup
                game_map.check_key_pickup(self.x, self.y)
        
        # Debug output (only occasionally to avoid spam)
        if movement_attempted and not moved and hasattr(self, '_debug_counter'):
            self._debug_counter = getattr(self, '_debug_counter', 0) + 1
            if self._debug_counter % 60 == 0:  # Print every 60 frames (1 second at 60 FPS)
                map_x, map_y = int(self.x // TILE_SIZE), int(self.y // TILE_SIZE)
                print(f"Movement blocked at ({self.x:.1f}, {self.y:.1f}) - Map pos: ({map_x}, {map_y})")
        elif not hasattr(self, '_debug_counter'):
            self._debug_counter = 0
    
    def draw_2d(self, screen):
        """Draw player on 2D map for debugging."""
        # Scale down coordinates for 2D map view
        scale_x = SCREEN_WIDTH // MAP_WIDTH // 4
        scale_y = SCREEN_HEIGHT // MAP_HEIGHT // 4
        
        # Player position on minimap
        player_x = int(self.x / TILE_SIZE * scale_x)
        player_y = int(self.y / TILE_SIZE * scale_y)
        
        # Draw player as a circle
        pygame.draw.circle(screen, RED, (player_x, player_y), 3)
        
        # Draw direction line
        line_length = 10
        end_x = player_x + int(self.dx * line_length)
        end_y = player_y + int(self.dy * line_length)
        pygame.draw.line(screen, RED, (player_x, player_y), (end_x, end_y), 2)
