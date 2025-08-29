"""
Texture manager for loading and handling wall textures.
Enhanced for realistic 3D rendering with proper lighting and depth.
"""

import pygame
import os
from settings import *

class TextureManager:
    """
    Manages loading and accessing textures for walls, floors, and other game elements.
    Enhanced for 3D rendering with lighting effects.
    """
    
    def __init__(self):
        self.textures = {}
        self.texture_size = 128  # Larger textures for better quality
        self.load_textures()
    
    def load_textures(self):
        """Load the stone brick wall texture and glass floor texture."""
        texture_path = "assets/textures"
        
        # Load wall texture
        wall_files = ["stone_brick_wall.jpg", "stone_brick_wall.png", "stone_brick_wall.avif"]
        wall_loaded = False
        
        for wall_file in wall_files:
            wall_path = os.path.join(texture_path, wall_file)
            try:
                if os.path.exists(wall_path):
                    wall_texture = pygame.image.load(wall_path).convert()
                    wall_texture = pygame.transform.smoothscale(wall_texture, (self.texture_size, self.texture_size))
                    self.textures['wall'] = wall_texture
                    print(f"Loaded stone brick wall texture from {wall_file} ({wall_texture.get_width()}x{wall_texture.get_height()})")
                    wall_loaded = True
                    break
            except Exception as e:
                print(f"Error loading wall texture {wall_file}: {e}")
                continue
        
        if not wall_loaded:
            print("Could not load wall texture, creating fallback")
            self.create_stone_brick_fallback()
        
        # Load floor texture
        floor_files = ["glass_floor.jpg", "glass_floor.png", "glass_floor.avif"]
        floor_loaded = False
        
        for floor_file in floor_files:
            floor_path = os.path.join(texture_path, floor_file)
            try:
                if os.path.exists(floor_path):
                    floor_texture = pygame.image.load(floor_path).convert()
                    floor_texture = pygame.transform.smoothscale(floor_texture, (self.texture_size, self.texture_size))
                    self.textures['floor'] = floor_texture
                    print(f"Loaded glass floor texture from {floor_file} ({floor_texture.get_width()}x{floor_texture.get_height()})")
                    floor_loaded = True
                    break
            except Exception as e:
                print(f"Error loading floor texture {floor_file}: {e}")
                continue
        
        if not floor_loaded:
            print("Could not load floor texture, creating fallback")
            self.create_glass_floor_fallback()
    
    def create_stone_brick_fallback(self):
        """Create a detailed stone brick fallback texture with mold effects."""
        texture = pygame.Surface((self.texture_size, self.texture_size))
        
        # Base stone color - greyish stone
        base_color = (120, 115, 110)
        texture.fill(base_color)
        
        # Create stone brick pattern
        brick_width = 32
        brick_height = 16
        mortar_color = (80, 75, 70)  # Darker mortar
        mold_color = (60, 80, 50)    # Greenish mold
        
        for y in range(0, self.texture_size, brick_height):
            # Offset every other row for realistic brick pattern
            offset = (brick_width // 2) if (y // brick_height) % 2 else 0
            
            for x in range(-offset, self.texture_size + offset, brick_width):
                # Draw mortar lines first
                pygame.draw.rect(texture, mortar_color, 
                               (x-1, y-1, brick_width+2, brick_height+2))
                
                # Draw individual brick with slight color variation
                brick_variation = (hash(f"{x}{y}") % 20 - 10)
                brick_color = tuple(min(255, max(0, c + brick_variation)) for c in base_color)
                pygame.draw.rect(texture, brick_color, 
                               (x+1, y+1, brick_width-2, brick_height-2))
                
                # Add mold/weathering effects randomly
                if hash(f"{x}{y}") % 7 == 0:  # Some bricks have mold
                    # Add small mold spots
                    mold_x = x + (hash(f"mold{x}{y}") % (brick_width-4)) + 2
                    mold_y = y + (hash(f"mold2{x}{y}") % (brick_height-4)) + 2
                    pygame.draw.circle(texture, mold_color, (mold_x, mold_y), 2)
                
                # Add weathering stains
                if hash(f"weather{x}{y}") % 5 == 0:
                    stain_color = tuple(max(0, c - 15) for c in brick_color)
                    stain_x = x + (hash(f"stain{x}{y}") % (brick_width-6)) + 3
                    stain_y = y + (hash(f"stain2{x}{y}") % (brick_height-6)) + 3
                    pygame.draw.circle(texture, stain_color, (stain_x, stain_y), 1)
        
        self.textures['wall'] = texture
        print("Created detailed stone brick fallback texture with mold effects")
    
    def create_glass_floor_fallback(self):
        """Create a glass floor fallback texture with transparency effects."""
        texture = pygame.Surface((self.texture_size, self.texture_size))
        
        # Base glass color - light blue/grey with transparency feel
        base_color = (150, 180, 200)
        texture.fill(base_color)
        
        # Add grid pattern to simulate glass panels
        grid_size = 16
        grid_color = (120, 150, 170)  # Slightly darker for grid lines
        
        for x in range(0, self.texture_size, grid_size):
            pygame.draw.line(texture, grid_color, (x, 0), (x, self.texture_size), 1)
        for y in range(0, self.texture_size, grid_size):
            pygame.draw.line(texture, grid_color, (0, y), (self.texture_size, y), 1)
        
        # Add some reflective highlights
        highlight_color = (200, 220, 240)
        for i in range(0, self.texture_size, 32):
            for j in range(0, self.texture_size, 32):
                # Add small highlight spots
                if (i + j) % 64 == 0:
                    pygame.draw.circle(texture, highlight_color, (i + 8, j + 8), 3)
        
        self.textures['floor'] = texture
        print("Created glass floor fallback texture")
    
    def get_texture(self, name):
        """Get a texture by name."""
        return self.textures.get(name, self.textures.get('wall'))
    
    def get_wall_texture(self, wall_type=1):
        """Get the stone brick wall texture."""
        return self.get_texture('wall')
    
    def get_floor_texture(self):
        """Get the glass floor texture."""
        return self.get_texture('floor')
    
    def get_pixel_color_with_lighting(self, texture_name, u, v, light_factor=1.0):
        """Get color at specific texture coordinates with lighting applied."""
        texture = self.get_texture(texture_name)
        if texture:
            # Convert u,v coordinates to pixel coordinates
            x = int(u * (texture.get_width() - 1))
            y = int(v * (texture.get_height() - 1))
            
            # Ensure coordinates are within bounds
            x = max(0, min(x, texture.get_width() - 1))
            y = max(0, min(y, texture.get_height() - 1))
            
            color = texture.get_at((x, y))
            
            # Apply lighting
            if light_factor != 1.0:
                color = tuple(int(c * light_factor) for c in color[:3])
            
            return color
        return WHITE
