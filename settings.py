"""
Configuration settings for the raycaster game.
"""

import math

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
HALF_WIDTH = SCREEN_WIDTH // 2
HALF_HEIGHT = SCREEN_HEIGHT // 2

# Colors (RGB)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)

# Map settings
TILE_SIZE = 64
MAP_WIDTH = 16
MAP_HEIGHT = 16

# Player settings
PLAYER_SIZE = 8
PLAYER_SPEED = 5  # Increased speed for better movement
ROTATION_SPEED = 0.15  # Slightly faster rotation

# Ray casting settings - Enhanced for better 3D effect
FOV = math.pi / 2.5  # Slightly wider FOV for more immersive experience
HALF_FOV = FOV / 2
NUM_RAYS = SCREEN_WIDTH  # Full resolution for better quality
DELTA_ANGLE = FOV / NUM_RAYS
MAX_DEPTH = int(MAP_WIDTH * TILE_SIZE * 1.5)  # Increased view distance

# Rendering settings - Enhanced for 3D effect
SCALE = SCREEN_WIDTH // NUM_RAYS  # Should be 1 pixel per ray
WALL_HEIGHT_MULTIPLIER = 20000  # Increased for more dramatic perspective

# Game settings
FPS = 60
