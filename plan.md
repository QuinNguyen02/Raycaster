# Ray Casting Game Development Plan

## 1. Overview
This project is a **2.5D first-person ray casting game** inspired by early 90s titles like *Wolfenstein 3D*.  
The player navigates a maze-like map rendered using a ray casting algorithm.  
We will implement basic movement, wall collisions, texture mapping, and simple enemy AI.

---

## 2. Goals
- Render a pseudo-3D world using ray casting.
- Support player movement and rotation.
- Implement wall collision detection.
- Add textured walls, floor, and ceiling.
- Add interactive objects (doors, enemies, pickups).
- Support a simple game loop with win/lose conditions.

---

## 3. Core Components

### 3.1 Game Loop
- **Initialize** game (load assets, create map, set player position).
- **Process Input** (keyboard/mouse).
- **Update** game state (player position, enemy movement).
- **Render** scene using ray casting.
- **Repeat** until game exit.

---

### 3.2 Map Representation (Detailed)

We’ll use a **2D integer grid** for the map, but with **distinct ID ranges** for different object categories:

| ID Range | Category         | Examples / Notes |
|----------|------------------|------------------|
| `0`      | Empty space      | Player can walk through. |
| `1`      | Wall             | Solid, blocks rays and movement. |
| `D`      | Doors            | May require a key to open; can be animated. |
| `10-19`  | Pickups (Items)  | Keys, health packs, ammo, weapons. |
| `E`      | Enemies          | Different enemy types; rendered as sprites. |

---

### 3.3 Player
- **Attributes**:
  - Position `(x, y)`
  - Direction vector `(dx, dy)`
  - Field of View (FOV) in radians (e.g., 60° → π/3)
  - Movement speed
  - Rotation speed
- **Controls**:
  - `W` / `S` → Forward / backward
  - `A` / `D` → Strafe left / right  
  - `Q` / `E` → Rotate left / right
  - `SPACE` → Shoot gun
  - (Optional) Mouse for smooth rotation.

---

### 3.4 Gun System
- **Weapon**: Basic gun that shoots projectiles
- **Shooting**: Instant hit-scan weapon (no travel time)
- **Hit Detection**: Ray casting to detect enemy hits
- **Visual Effects**: 
  - Muzzle flash when shooting
  - Hit effects when enemy is destroyed
  - Enemy removal upon hit
- **Controls**: SPACE bar to shoot

---

### 3.5 Ray Casting Algorithm
For each vertical screen column:
1. **Calculate ray angle** based on player direction + column offset.
2. **Step through the map grid** using DDA (Digital Differential Analyzer) until a wall is hit.
3. **Calculate wall distance** to avoid fish-eye distortion.
4. **Determine wall slice height** on screen.
5. **Draw vertical strip** with correct scaling & texture mapping.

---

### 3.6 Rendering
- **Walls**: Apply texture scaling based on hit position.
- **Floor & Ceiling**: Use a flat color or texture mapping.
- **Sprites** (optional): Billboarding technique for enemies & pickups.

---

### 3.7 Collision Detection
- When moving:
  - Check the next position in the map grid.
  - If the cell is a wall (`1`), prevent movement.
  - Allow sliding along walls for smoother navigation.

---

### 3.8 Enemies (Optional for First Version)
- Store enemies as `(x, y, type)`.
- Simple AI:
  - Patrol between waypoints.
  - Chase player if within detection radius.
- Ray cast sprites for rendering enemies.

---

## 4. Development Milestones

### Milestone 1: Setup & Basics
- [ ] Initialize game window.
- [ ] Load and store map grid.
- [ ] Draw 2D top-down map for debugging.

### Milestone 2: Basic Ray Casting
- [ ] Implement DDA algorithm for wall hits.
- [ ] Draw vertical slices for walls.
- [ ] Handle FOV & fish-eye correction.

### Milestone 3: Movement & Collision
- [ ] Implement player movement & rotation.
- [ ] Add wall collision detection.

### Milestone 4: Texturing
- [ ] Load wall textures.
- [ ] Map textures to walls based on hit position.

### Milestone 5: Floor & Ceiling
- [ ] Render flat colors or basic textures for floor & ceiling.

### Milestone 6: Sprites & Objects
- [ ] Implement sprite rendering.
- [ ] Add pickups, doors, enemies.

### Milestone 9: Game Logic  
- [ ] Add win/lose conditions.
- [ ] Add HUD (health, ammo, score).

---

## 5. Tools & Libraries
- **Language**: Python, C++, or JavaScript (depending on platform).
- **Graphics**:
  - Python → `pygame`
  - C++ → SDL2
  - JavaScript → HTML5 Canvas / WebGL
- **Assets**: Free textures from OpenGameArt.

---

## 6. Stretch Goals
- Dynamic lighting & shadows.
- Minimap overlay.
- Sound effects & background music.
- Multiple levels with level loading.

---

## 7. References
- [Lode's Computer Graphics Tutorial - Raycasting](https://lodev.org/cgtutor/raycasting.html)
- [Permadi Ray Casting Tutorial](https://permadi.com/1996/05/ray-casting-tutorial-table-of-contents/)

