"""
Main game class that orchestrates the game loop and components.
Implements the game loop as specified in the plan:
1. Initialize game
2. Process input
3. Update game state
4. Render scene
5. Repeat until exit
"""

import pygame
import sys
from settings import *
from map import Map
from player import Player
from raycaster import RayCaster

class Game:
    """
    Main game class that handles the game loop and coordinates all components.
    """
    
    def __init__(self):
        # Initialize pygame
        pygame.init()
        
        # Create display surface
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Raycaster Game")
        
        # Game clock for FPS control
        self.clock = pygame.time.Clock()
        
        # Game state
        self.running = True
        self.debug_mode = False  # Toggle 2D map view
        self.game_won = False
        
        # Gun system
        self.gun_cooldown = 0
        self.muzzle_flash = 0
        
        # Initialize game components
        # Create a temporary player for map initialization
        temp_player = Player(2 * TILE_SIZE, 2 * TILE_SIZE)
        self.game_map = Map(temp_player)
        
        # Place player at a safe spawn position
        start_x, start_y = self.game_map.find_spawn_position()
        self.player = Player(start_x, start_y)
        
        # Update map's player reference
        self.game_map.player = self.player
        
        print(f"Player spawned at ({start_x}, {start_y})")
        
        # Initialize raycaster
        self.raycaster = RayCaster(self.game_map)
        
        print("Raycaster Game initialized!")
        print("Controls:")
        print("  W/S - Move forward/backward")
        print("  A/D - Strafe left/right")
        print("  Q/E or Arrow Keys - Rotate")
        print("  SPACE - Shoot gun")
        print("  ESC - Exit game")
        print("  Stone brick walls and glass floor loaded!")
        print("  Minimap always visible in top-left corner")
    
    def handle_events(self):
        """Process input events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_SPACE:
                    self.shoot()
    
    def update(self):
        """Update game state."""
        # Update player (handles movement and collision)
        self.player.update(self.game_map)
        
        # Check for door exit
        if self.game_map.check_door_exit(self.player.x, self.player.y):
            self.game_won = True
        
        # Update enemies
        self.game_map.update_enemies()
        
        # Update gun effects
        if self.gun_cooldown > 0:
            self.gun_cooldown -= 1
        if self.muzzle_flash > 0:
            self.muzzle_flash -= 1
    
    def render(self):
        """Render the game scene."""
        # Check if game is won
        if self.game_won:
            self.draw_win_screen()
        else:
            # Always render 3D raycasted view
            self.raycaster.cast_rays(self.screen, self.player)
            
            # Always show minimap in top-left corner
            self.game_map.draw_2d_map(self.screen, self.player)
            
            # Draw gun effects
            self.draw_gun_effects()
            
            # Draw game HUD
            self.draw_hud()
        
        # Update display
        pygame.display.flip()
    
    def shoot(self):
        """Handle gun shooting."""
        if self.gun_cooldown <= 0:
            self.gun_cooldown = 15  # Cooldown frames (quarter second at 60fps)
            self.muzzle_flash = 5   # Muzzle flash frames
            
            # Check if we hit an enemy
            hit_enemy = self.check_gun_hit()
            if hit_enemy:
                print("Enemy hit!")
                # Add hit effect
                self.add_hit_effect()
    
    def check_gun_hit(self):
        """Check if the gun shot hits an enemy using raycasting."""
        import math
        
        # Cast a ray in the direction the player is facing
        ray_angle = self.player.angle
        ray_dx = math.cos(ray_angle)
        ray_dy = math.sin(ray_angle)
        
        # Step through the ray to find enemies
        step_size = 5
        max_distance = 500
        
        for distance in range(0, max_distance, step_size):
            # Calculate current ray position
            ray_x = self.player.x + ray_dx * distance
            ray_y = self.player.y + ray_dy * distance
            
            # Check if ray hit a wall (stop checking)
            map_x = int(ray_x // TILE_SIZE)
            map_y = int(ray_y // TILE_SIZE)
            if self.game_map.is_wall(map_x, map_y):
                break
            
            # Check if ray hit an enemy
            for i, enemy in enumerate(self.game_map.enemies):
                enemy_pixel_x = enemy['x'] * TILE_SIZE + TILE_SIZE // 2
                enemy_pixel_y = enemy['y'] * TILE_SIZE + TILE_SIZE // 2
                
                # Check if ray is close to enemy position
                dist_to_enemy = math.sqrt((ray_x - enemy_pixel_x)**2 + (ray_y - enemy_pixel_y)**2)
                if dist_to_enemy < TILE_SIZE // 2:  # Hit if within enemy radius
                    # Remove the enemy
                    self.game_map.enemies.pop(i)
                    return True
        
        return False
    
    def add_hit_effect(self):
        """Add visual effect when enemy is hit."""
        # Simple flash effect (could be expanded)
        self.muzzle_flash = 10  # Longer flash for hit
    
    def draw_gun_effects(self):
        """Draw gun visual effects."""
        # Draw simple crosshair first
        crosshair_size = 8
        center_x, center_y = SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2
        
        # Horizontal line
        pygame.draw.line(self.screen, WHITE, 
                        (center_x - crosshair_size, center_y), 
                        (center_x + crosshair_size, center_y), 1)
        # Vertical line  
        pygame.draw.line(self.screen, WHITE,
                        (center_x, center_y - crosshair_size),
                        (center_x, center_y + crosshair_size), 1)
        
        # Draw muzzle flash at crosshair position
        if self.muzzle_flash > 0:
            # Fire-like muzzle flash at crosshair center
            flash_intensity = self.muzzle_flash / 5.0  # Fade effect
            
            # Position at crosshair center
            flash_x = center_x
            flash_y = center_y
            
            # Multiple fire colors with different sizes
            colors_and_sizes = [
                ((255, 100, 0), 15),    # Orange core
                ((255, 150, 0), 12),    # Yellow-orange middle  
                ((255, 200, 50), 8),    # Yellow outer
                ((255, 255, 100), 5),   # Bright yellow tip
            ]
            
            for color, base_size in colors_and_sizes:
                # Apply intensity fade (ensure valid color values)
                fade_color = tuple(max(0, min(255, int(c * flash_intensity))) for c in color)
                size = int(base_size * flash_intensity)
                
                if size > 0:
                    pygame.draw.circle(self.screen, fade_color, (flash_x, flash_y), size)
    
    def draw_hud(self):
        """Draw game HUD information."""
        font = pygame.font.Font(None, 36)
        
        # Key status
        key_text = "KEY: COLLECTED" if self.game_map.has_key else "KEY: FIND IT!"
        key_color = (0, 255, 0) if self.game_map.has_key else (255, 255, 0)
        key_surface = font.render(key_text, True, key_color)
        self.screen.blit(key_surface, (SCREEN_WIDTH - 200, 20))
    
    def draw_win_screen(self):
        """Draw the win screen."""
        # Fill screen with dark background
        self.screen.fill((0, 50, 0))
        
        # Draw win text
        font = pygame.font.Font(None, 72)
        win_text = font.render("YOU WIN!", True, (0, 255, 0))
        win_rect = win_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 50))
        self.screen.blit(win_text, win_rect)
        
        # Draw instructions
        font = pygame.font.Font(None, 36)
        exit_text = font.render("Press ESC to exit", True, WHITE)
        exit_rect = exit_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 50))
        self.screen.blit(exit_text, exit_rect)
    
    def run(self):
        """Main game loop."""
        print("Starting game loop...")
        
        while self.running:
            # Process input
            self.handle_events()
            
            # Update game state
            self.update()
            
            # Render scene
            self.render()
            
            # Maintain FPS
            self.clock.tick(FPS)
        
        print("Game loop ended.")
        
    def cleanup(self):
        """Clean up resources."""
        pygame.quit()
        sys.exit()
