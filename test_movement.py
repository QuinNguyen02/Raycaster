#!/usr/bin/env python3
"""
Movement test script to debug WASD controls
"""

import pygame
import sys
from settings import *

def test_movement():
    pygame.init()
    screen = pygame.display.set_mode((400, 300))
    pygame.display.set_caption("Movement Test")
    clock = pygame.time.Clock()
    
    # Simple test position
    x, y = 200, 150
    speed = 5
    
    print("Movement Test - Use WASD to move the red square")
    print("Press ESC to exit")
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                running = False
        
        # Get pressed keys
        keys = pygame.key.get_pressed()
        
        # Test movement
        old_x, old_y = x, y
        if keys[pygame.K_w]:
            y -= speed
            print(f"W pressed: y {old_y} -> {y}")
        if keys[pygame.K_s]:
            y += speed
            print(f"S pressed: y {old_y} -> {y}")
        if keys[pygame.K_a]:
            x -= speed
            print(f"A pressed: x {old_x} -> {x}")
        if keys[pygame.K_d]:
            x += speed
            print(f"D pressed: x {old_x} -> {x}")
        
        # Keep within bounds
        x = max(10, min(390, x))
        y = max(10, min(290, y))
        
        # Draw
        screen.fill(BLACK)
        pygame.draw.rect(screen, RED, (x-10, y-10, 20, 20))
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()

if __name__ == "__main__":
    test_movement()
