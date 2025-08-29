"""
Ray casting implementation for the raycaster game.
Implements the DDA (Digital Differential Analyzer) algorithm for wall detection.
"""

import pygame
import math
from settings import *
from texture_manager import TextureManager

class RayCaster:
    """
    Handles ray casting for 3D rendering.
    For each vertical screen column:
    1. Calculate ray angle based on player direction + column offset
    2. Step through the map grid using DDA until a wall is hit
    3. Calculate wall distance to avoid fish-eye distortion
    4. Determine wall slice height on screen
    5. Draw vertical strip with correct scaling
    """
    
    def __init__(self, game_map):
        self.game_map = game_map
        self.texture_manager = TextureManager()
        
    def cast_rays(self, screen, player):
        """Cast rays and render the enhanced 3D view with proper lighting and depth."""
        # Clear the screen
        screen.fill(BLACK)
        
        # Draw enhanced floor and ceiling with perspective
        self.draw_enhanced_background(screen, player)
        
        # Cast rays for each screen column
        for ray in range(NUM_RAYS):
            # Calculate ray angle
            ray_angle = player.angle - HALF_FOV + (ray * DELTA_ANGLE)
            
            # Cast the ray and get distance to wall
            distance, wall_hit_x, wall_hit_y, side, hit_tile_type = self.cast_single_ray(player, ray_angle)
            
            # Remove fish-eye effect
            distance *= math.cos(player.angle - ray_angle)
            
            # Calculate wall height on screen with enhanced perspective
            if distance > 0:
                wall_height = min(int(WALL_HEIGHT_MULTIPLIER / distance), SCREEN_HEIGHT * 2)
            else:
                wall_height = SCREEN_HEIGHT
            
            # Ensure minimum wall height for visibility
            wall_height = max(wall_height, 10)
            
            # Calculate wall top and bottom
            wall_top = (SCREEN_HEIGHT - wall_height) // 2
            wall_bottom = wall_top + wall_height
            
            # Draw textured wall slice based on tile type
            if hit_tile_type == 3:  # Door
                self.draw_door_wall(screen, ray, wall_top, wall_height, 
                                   wall_hit_x, wall_hit_y, distance, side)
            else:  # Regular wall
                self.draw_textured_wall(screen, ray, wall_top, wall_height, 
                                      wall_hit_x, wall_hit_y, distance, side)
        
        # Draw enemies in 3D view
        self.draw_enemies_3d(screen, player)
        
        # Draw keys in 3D view
        self.draw_keys_3d(screen, player)
        
        # Add atmospheric effects
        # self.add_atmospheric_effects(screen, player)  # Commented out for simplicity
    
    def cast_single_ray(self, player, ray_angle):
        """Cast a single ray and return the distance to the nearest wall."""
        # Normalize ray angle
        ray_angle = ray_angle % (2 * math.pi)
        
        # Ray direction
        ray_dx = math.cos(ray_angle)
        ray_dy = math.sin(ray_angle)
        
        # Current position
        current_x = player.x
        current_y = player.y
        
        # DDA variables
        if ray_dx != 0:
            delta_dist_x = abs(1 / ray_dx)
        else:
            delta_dist_x = float('inf')
            
        if ray_dy != 0:
            delta_dist_y = abs(1 / ray_dy)
        else:
            delta_dist_y = float('inf')
        
        # Calculate step direction and initial side_dist
        map_x = int(current_x // TILE_SIZE)
        map_y = int(current_y // TILE_SIZE)
        
        if ray_dx < 0:
            step_x = -1
            side_dist_x = (current_x / TILE_SIZE - map_x) * delta_dist_x
        else:
            step_x = 1
            side_dist_x = (map_x + 1.0 - current_x / TILE_SIZE) * delta_dist_x
            
        if ray_dy < 0:
            step_y = -1
            side_dist_y = (current_y / TILE_SIZE - map_y) * delta_dist_y
        else:
            step_y = 1
            side_dist_y = (map_y + 1.0 - current_y / TILE_SIZE) * delta_dist_y
        
        # Perform DDA
        hit = False
        side = 0  # 0 for x-side, 1 for y-side
        hit_tile_type = 1  # Track what type of tile was hit
        
        while not hit:
            # Jump to next map square, either in x-direction, or in y-direction
            if side_dist_x < side_dist_y:
                side_dist_x += delta_dist_x
                map_x += step_x
                side = 0
            else:
                side_dist_y += delta_dist_y
                map_y += step_y
                side = 1
                
            # Check if ray has hit a wall
            tile_type = self.game_map.get_tile(map_x, map_y)
            if tile_type == 1 or (tile_type == 3 and not self.game_map.has_key):  # Wall or locked door
                hit = True
                hit_tile_type = tile_type
        
        # Calculate distance
        if side == 0:
            perp_wall_dist = (map_x - current_x / TILE_SIZE + (1 - step_x) / 2) / ray_dx
        else:
            perp_wall_dist = (map_y - current_y / TILE_SIZE + (1 - step_y) / 2) / ray_dy
            
        distance = perp_wall_dist * TILE_SIZE
        
        # Calculate exact hit position for texture mapping (future use)
        wall_hit_x = current_x + ray_dx * distance
        wall_hit_y = current_y + ray_dy * distance
        
        return distance, wall_hit_x, wall_hit_y, side, hit_tile_type
    
    def draw_simple_wall(self, screen, x, wall_top, wall_height, distance):
        """Draw a simple colored wall for testing."""
        # Simple gray color with distance shading
        brightness = max(50, 255 - int(distance / 2))
        color = (brightness, brightness, brightness)
        
        wall_start = max(0, wall_top)
        wall_end = min(SCREEN_HEIGHT, wall_top + wall_height)
        
        if x >= 0 and x < SCREEN_WIDTH and wall_end > wall_start:
            pygame.draw.line(screen, color, (x, wall_start), (x, wall_end))
    
    def draw_textured_wall(self, screen, x, wall_top, wall_height, wall_hit_x, wall_hit_y, distance, side):
        """Draw a simple textured wall slice with stone brick texture."""
        # Calculate texture coordinates
        if side == 0:  # Vertical wall
            wall_x = wall_hit_y % TILE_SIZE
        else:  # Horizontal wall
            wall_x = wall_hit_x % TILE_SIZE
        
        # Normalize wall_x to 0-1 range for texture mapping
        wall_x = wall_x / TILE_SIZE
        
        # Get the stone brick texture
        texture = self.texture_manager.get_texture('wall')
        
        # Calculate texture column to sample from
        tex_x = int(wall_x * (texture.get_width() - 1))
        tex_x = max(0, min(tex_x, texture.get_width() - 1))
        
        # Simple wall rendering
        wall_start = max(0, wall_top)
        wall_end = min(SCREEN_HEIGHT, wall_top + wall_height)
        
        if wall_height > 0 and wall_end > wall_start and x >= 0 and x < SCREEN_WIDTH:
            tex_height = texture.get_height()
            
            # Draw each pixel of the wall column
            for screen_y in range(wall_start, wall_end):
                # Calculate texture y coordinate
                texture_progress = (screen_y - wall_top) / wall_height
                tex_y = int(texture_progress * (tex_height - 1))
                tex_y = max(0, min(tex_y, tex_height - 1))
                
                # Get color from texture
                color = texture.get_at((tex_x, tex_y))
                
                # Simple distance shading
                distance_factor = max(0.3, 1 - (distance / 800))
                shaded_color = (
                    int(color[0] * distance_factor),
                    int(color[1] * distance_factor),
                    int(color[2] * distance_factor)
                )
                
                # Draw the pixel
                screen.set_at((x, screen_y), shaded_color)
    
    def get_wall_color(self, wall_hit_x, wall_hit_y, distance):
        """Get wall color with simple shading based on distance and orientation."""
        # Base wall color
        base_color = 200
        
        # Apply distance-based shading (darker when further)
        shade_factor = max(0.3, 1 - (distance / (MAX_DEPTH * 0.7)))
        
        # Simple wall orientation detection for varied shading
        # This is a simplified approach - can be improved with proper normal calculation
        wall_x_int = int(wall_hit_x // TILE_SIZE)
        wall_y_int = int(wall_hit_y // TILE_SIZE)
        
        # Different shades for different wall faces
        if abs(wall_hit_x % TILE_SIZE) < 1 or abs(wall_hit_x % TILE_SIZE) > TILE_SIZE - 1:
            # Vertical wall face
            color_value = int(base_color * shade_factor)
        else:
            # Horizontal wall face (slightly darker)
            color_value = int(base_color * shade_factor * 0.7)
        
        color_value = max(0, min(255, color_value))
        return (color_value, color_value, color_value)
    
    def draw_enhanced_textured_wall(self, screen, x, wall_top, wall_height, wall_hit_x, wall_hit_y, distance, side, ray_angle):
        """Draw a textured wall slice with the single stone brick texture."""
        # Calculate texture coordinates
        if side == 0:  # Vertical wall
            wall_x = wall_hit_y % TILE_SIZE
        else:  # Horizontal wall
            wall_x = wall_hit_x % TILE_SIZE
        
        # Normalize wall_x to 0-1 range for texture mapping
        wall_x = wall_x / TILE_SIZE
        
        # Get the stone brick texture
        texture = self.texture_manager.get_texture('wall')
        
        # Enhanced lighting calculation
        base_light = 1.0
        
        # Distance-based lighting (fog effect)
        distance_factor = max(0.1, 1 - (distance / (MAX_DEPTH * 0.9)))
        
        # Wall orientation lighting (different sides have different brightness)
        orientation_factor = 0.8 if side == 1 else 1.0
        
        # Angular lighting (walls facing player are brighter)
        angle_diff = abs(ray_angle - math.atan2(wall_hit_y - TILE_SIZE//2, wall_hit_x - TILE_SIZE//2))
        angle_factor = 0.7 + 0.3 * math.cos(angle_diff)
        
        # Combine all lighting factors
        light_factor = base_light * distance_factor * orientation_factor * angle_factor
        light_factor = max(0.1, min(1.0, light_factor))
        
        # Calculate texture column to sample from
        tex_x = int(wall_x * (texture.get_width() - 1))
        tex_x = max(0, min(tex_x, texture.get_width() - 1))
        
        # Enhanced wall rendering with better scaling
        wall_start = max(0, wall_top)
        wall_end = min(SCREEN_HEIGHT, wall_top + wall_height)
        
        if wall_height > 0 and wall_end > wall_start and x >= 0 and x < SCREEN_WIDTH:
            # Create a scaled column from the texture with better interpolation
            column_height = wall_end - wall_start
            tex_height = texture.get_height()
            
            # Draw each pixel of the wall column
            for screen_y in range(wall_start, wall_end):
                # Calculate texture y coordinate with proper perspective
                texture_progress = (screen_y - wall_top) / wall_height
                tex_y = int(texture_progress * (tex_height - 1))
                tex_y = max(0, min(tex_y, tex_height - 1))
                
                # Get color from texture
                color = texture.get_at((tex_x, tex_y))
                
                # Apply enhanced lighting with color preservation
                if light_factor < 1.0:
                    # Better lighting that preserves color relationships
                    r, g, b = color[:3]
                    r = int(r * light_factor)
                    g = int(g * light_factor)
                    b = int(b * light_factor)
                    shaded_color = (r, g, b)
                else:
                    shaded_color = color[:3]
                
                # Add depth-based atmospheric perspective (slight blue tint for distance)
                if distance > MAX_DEPTH * 0.5:
                    fog_factor = (distance - MAX_DEPTH * 0.5) / (MAX_DEPTH * 0.5)
                    fog_factor = min(0.3, fog_factor)
                    r, g, b = shaded_color
                    r = int(r * (1 - fog_factor) + 64 * fog_factor)
                    g = int(g * (1 - fog_factor) + 64 * fog_factor)
                    b = int(b * (1 - fog_factor) + 96 * fog_factor)
                    shaded_color = (r, g, b)
                
                # Draw the pixel strip with the enhanced color
                if x < SCREEN_WIDTH and screen_y >= 0 and screen_y < SCREEN_HEIGHT:
                    screen.set_at((x, screen_y), shaded_color)
    
    def draw_enhanced_background(self, screen, player):
        """Draw simple ceiling and glass floor with texture."""
        # Simple dark ceiling
        pygame.draw.rect(screen, (50, 50, 50), (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT // 2))
        
        # Simple textured floor
        floor_texture = self.texture_manager.get_floor_texture()
        
        # Draw simple tiled floor
        tile_size = 64
        for y in range(SCREEN_HEIGHT // 2, SCREEN_HEIGHT, tile_size):
            for x in range(0, SCREEN_WIDTH, tile_size):
                # Scale texture to tile size
                scaled_texture = pygame.transform.scale(floor_texture, (tile_size, tile_size))
                screen.blit(scaled_texture, (x, y))
    
    def add_atmospheric_effects(self, screen, player):
        """Add atmospheric effects like depth cueing and subtle fog."""
        # Create a subtle vignette effect
        vignette_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        vignette_surface.set_alpha(30)
        
        # Draw radial gradient for vignette
        center_x, center_y = SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2
        max_radius = max(SCREEN_WIDTH, SCREEN_HEIGHT) // 2
        
        for radius in range(max_radius, 0, -5):
            alpha = int(255 * (max_radius - radius) / max_radius * 0.3)
            color = (0, 0, 0, alpha)
            pygame.draw.circle(vignette_surface, color, (center_x, center_y), radius)
        
        screen.blit(vignette_surface, (0, 0), special_flags=pygame.BLEND_MULT)
    
    def draw_enemies_3d(self, screen, player):
        """Draw enemies as red blocks in the 3D view."""
        for enemy in self.game_map.enemies:
            enemy_x = enemy['x'] * TILE_SIZE + TILE_SIZE // 2
            enemy_y = enemy['y'] * TILE_SIZE + TILE_SIZE // 2
            
            # Calculate distance from player to enemy
            dx = enemy_x - player.x
            dy = enemy_y - player.y
            distance = math.sqrt(dx * dx + dy * dy)
            
            if distance < MAX_DEPTH:  # Only render if within view distance
                # Check if there's a clear line of sight to the enemy
                if self.has_line_of_sight(player.x, player.y, enemy_x, enemy_y):
                    # Calculate angle from player to enemy
                    enemy_angle = math.atan2(dy, dx)
                    
                    # Normalize angle relative to player's view
                    angle_diff = enemy_angle - player.angle
                    
                    # Normalize angle difference to [-pi, pi]
                    while angle_diff > math.pi:
                        angle_diff -= 2 * math.pi
                    while angle_diff < -math.pi:
                        angle_diff += 2 * math.pi
                    
                    # Check if enemy is within field of view
                    if abs(angle_diff) <= HALF_FOV:
                        # Calculate screen x position
                        screen_x = int(HALF_WIDTH + (angle_diff / HALF_FOV) * HALF_WIDTH)
                        
                        if 0 <= screen_x < SCREEN_WIDTH:
                            # Calculate enemy size based on distance (make it huge!)
                            enemy_size = min(int(TILE_SIZE * 600 / distance), 400)
                            
                            # Calculate screen y position (enemy on the floor, taking up significant height)
                            screen_y = SCREEN_HEIGHT - enemy_size + 20  # Bottom of screen
                            
                            # Draw enemy as large red circle
                            enemy_center = (screen_x, screen_y)
                            pygame.draw.circle(screen, RED, enemy_center, enemy_size // 2)
                            
                            # Add black outline for better visibility
                            pygame.draw.circle(screen, BLACK, enemy_center, enemy_size // 2, 4)
    
    def has_line_of_sight(self, x1, y1, x2, y2):
        """Check if there's a clear line of sight between two points (no walls blocking)."""
        # Use simple line-of-sight algorithm
        steps = int(math.sqrt((x2 - x1)**2 + (y2 - y1)**2) / 10)  # Check every 10 pixels
        
        if steps == 0:
            return True
            
        dx = (x2 - x1) / steps
        dy = (y2 - y1) / steps
        
        for i in range(steps):
            check_x = x1 + dx * i
            check_y = y1 + dy * i
            
            # Convert to map coordinates
            map_x = int(check_x // TILE_SIZE)
            map_y = int(check_y // TILE_SIZE)
            
            # If we hit a wall, no line of sight
            if self.game_map.is_wall(map_x, map_y):
                return False
                
        return True
    
    def draw_door_wall(self, screen, x, wall_top, wall_height, wall_hit_x, wall_hit_y, distance, side):
        """Draw a door wall with special coloring."""
        # Green color for door when unlocked, red when locked
        if self.game_map.has_key:
            base_color = (0, 128, 0)  # Green
        else:
            base_color = (128, 0, 0)  # Red
        
        # Apply distance shading
        brightness_factor = max(0.3, 1.0 - distance / 800)
        color = tuple(int(c * brightness_factor) for c in base_color)
        
        # Draw the door wall
        wall_start = max(0, wall_top)
        wall_end = min(SCREEN_HEIGHT, wall_top + wall_height)
        
        if wall_end > wall_start:
            pygame.draw.line(screen, color, (x, wall_start), (x, wall_end))
    
    def draw_keys_3d(self, screen, player):
        """Draw keys in the 3D view."""
        # Find all keys in the map
        for y in range(len(self.game_map.world_map)):
            for x in range(len(self.game_map.world_map[0])):
                if self.game_map.world_map[y][x] == 2:  # Key
                    # Key position (center of tile)
                    key_x = x * TILE_SIZE + TILE_SIZE // 2
                    key_y = y * TILE_SIZE + TILE_SIZE // 2
                    
                    # Calculate distance from player
                    dx = key_x - player.x
                    dy = key_y - player.y
                    distance = math.sqrt(dx*dx + dy*dy)
                    
                    # Only render if close enough and visible
                    if distance < 500 and self.has_line_of_sight(player.x, player.y, key_x, key_y):
                        # Calculate angle from player to key
                        angle_to_key = math.atan2(dy, dx)
                        angle_diff = angle_to_key - player.angle
                        
                        # Normalize angle difference
                        while angle_diff > math.pi:
                            angle_diff -= 2 * math.pi
                        while angle_diff < -math.pi:
                            angle_diff += 2 * math.pi
                        
                        # Check if key is in field of view
                        if abs(angle_diff) < HALF_FOV:
                            # Calculate screen x position
                            screen_x = SCREEN_WIDTH // 2 + int(angle_diff / HALF_FOV * SCREEN_WIDTH // 2)
                            
                            # Calculate size based on distance
                            key_size = min(int(TILE_SIZE * 200 / distance), 100)
                            
                            # Calculate screen y position (floating in air)
                            screen_y = SCREEN_HEIGHT // 2
                            
                            # Draw key as yellow diamond
                            key_points = [
                                (screen_x, screen_y - key_size//2),  # Top
                                (screen_x + key_size//2, screen_y),  # Right
                                (screen_x, screen_y + key_size//2),  # Bottom
                                (screen_x - key_size//2, screen_y)   # Left
                            ]
                            pygame.draw.polygon(screen, (255, 255, 0), key_points)
                            pygame.draw.polygon(screen, BLACK, key_points, 2)
