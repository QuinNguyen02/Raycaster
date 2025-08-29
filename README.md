# Raycaster Game - Stone Dungeon Edition

A realistic 2.5D first-person raycaster game featuring weathered stone brick walls and atmospheric lighting. Built with pygame for an immersive dungeon-crawling experience.

## Installation

1. Make sure you have Python 3.7+ installed
2. Install required dependencies:
   ```bash
   pip install pygame numpy
   ```

## Running the Game

```bash
python main.py
```

## Level Editor

Create custom levels with the included level editor:
```bash
python level_editor.py
```

## Controls

- **W/S** - Move forward/backward
- **A/D** - Strafe left/right  
- **Q/E or Arrow Keys** - Rotate left/right
- **SPACE** - Shoot gun
- **ESC** - Exit game

## Visual Features

- ✅ **Stone Brick Walls** - Realistic stone texture with custom textures
- ✅ **Glass Floor** - Custom textured floor 
- ✅ **Moving Red Enemies** - Circle-shaped enemies that move around the maze
- ✅ **Gun System** - Shoot enemies with SPACE bar and realistic muzzle flash
- ✅ **Hit Detection** - Ray-cast based shooting with enemy destruction
- ✅ **Dynamic Minimap** - Shows player (green) and enemies (red squares) with real-time updates
- ✅ **Enhanced Maze** - Complex maze layout with rooms and corridors
- ✅ **Smooth Movement** - Improved collision detection and player controls
- ✅ **Crosshair** - Aiming reticle for precise shooting

## Development Status

This implementation covers **Milestones 1-8** from the plan:
- [x] Game window and map loading
- [x] Basic ray casting with DDA
- [x] Player movement and collision
- [x] FOV and fish-eye correction
- [x] Texture mapping with custom textures
- [x] Enemy system with movement and rendering
- [x] Gun system with shooting and hit detection
- [x] Visual effects and enhanced gameplay

## Level Design

Levels are stored as simple text files in the `levels/` directory:
- `level1.txt` - Basic maze layout
- `level2.txt` - More complex maze (for future use)

Each level file uses:
- `1` = Wall
- `0` = Empty space

To create new levels, simply edit the text files or create new ones.

## Next Steps

- Texture mapping improvements
- Sprite rendering for objects/enemies
- Multiple level support with level switching
- Game logic and HUD
- Sound effects and music

## Architecture

- `main.py` - Entry point
- `game.py` - Main game loop and coordination
- `settings.py` - Configuration constants
- `map.py` - Map representation and management
- `player.py` - Player movement and controls
- `raycaster.py` - Ray casting algorithm implementation
