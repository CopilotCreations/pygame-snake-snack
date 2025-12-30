# Snake Game User Guide

## Table of Contents

1. [Installation](#installation)
2. [Quick Start](#quick-start)
3. [How to Play](#how-to-play)
4. [Controls](#controls)
5. [Game Rules](#game-rules)
6. [Configuration](#configuration)
7. [Troubleshooting](#troubleshooting)

---

## Installation

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

### Step-by-Step Installation

1. **Clone or download the project**

   ```bash
   git clone <repository-url>
   cd pygame-snake-snack
   ```

2. **Create a virtual environment (recommended)**

   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

---

## Quick Start

Run the game with a single command:

```bash
python run.py
```

A game window will open and you can start playing immediately!

---

## How to Play

### Objective

Guide your snake to eat food and grow as long as possible without crashing.

### Gameplay Flow

1. **Start**: The game begins immediately with a snake in the center of the screen
2. **Eat**: Navigate to the red food squares to eat them
3. **Grow**: Each food eaten increases your snake's length by 1
4. **Score**: Your score increases by 1 for each food eaten
5. **Survive**: Avoid hitting walls and your own body
6. **Game Over**: When you crash, you can restart or quit

---

## Controls

### Movement

| Key | Action |
|-----|--------|
| ↑ (Up Arrow) | Move Up |
| ↓ (Down Arrow) | Move Down |
| ← (Left Arrow) | Move Left |
| → (Right Arrow) | Move Right |

### Alternative Movement (WASD)

| Key | Action |
|-----|--------|
| W | Move Up |
| S | Move Down |
| A | Move Left |
| D | Move Right |

### Game Controls

| Key | Action |
|-----|--------|
| ESC | Quit game |
| R | Restart (after game over) |

### Notes

- You cannot reverse direction 180° (e.g., switch from moving right to moving left instantly)
- Direction changes take effect on the next game tick

---

## Game Rules

### Movement

- The snake moves in discrete steps on a grid
- Movement is continuous in the current direction
- The game runs at 10 frames per second (adjustable)

### Eating Food

- Food appears as red squares on the grid
- When the snake's head touches food, it is eaten
- After eating, the snake grows by one segment
- New food appears in a random unoccupied location

### Game Over Conditions

The game ends when:

1. **Wall Collision**: The snake hits any edge of the playing area
2. **Self Collision**: The snake's head touches any part of its body

### Scoring

- Start: 0 points
- Each food eaten: +1 point
- Final score is displayed on the game over screen

---

## Configuration

Game settings can be modified in `src/constants.py`:

### Window Settings

```python
WINDOW_WIDTH = 640   # Window width in pixels
WINDOW_HEIGHT = 480  # Window height in pixels
CELL_SIZE = 20       # Size of each grid cell in pixels
```

### Game Speed

```python
FPS = 10  # Frames per second (higher = faster game)
```

Recommended values:
- **Easy**: 5-8 FPS
- **Normal**: 10 FPS (default)
- **Hard**: 12-15 FPS
- **Extreme**: 20+ FPS

### Snake Settings

```python
INITIAL_SNAKE_LENGTH = 3  # Starting length of the snake
```

### Colors

```python
COLOR_BACKGROUND = (0, 0, 0)      # Black background
COLOR_SNAKE_HEAD = (0, 200, 0)    # Bright green head
COLOR_SNAKE_BODY = (0, 150, 0)    # Dark green body
COLOR_FOOD = (255, 0, 0)          # Red food
COLOR_TEXT = (255, 255, 255)      # White text
```

---

## Troubleshooting

### "pygame not found" Error

**Problem**: `ModuleNotFoundError: No module named 'pygame'`

**Solution**: Install pygame:
```bash
pip install pygame
```

### Game Window Doesn't Open

**Problem**: Game starts but no window appears

**Solutions**:
1. Check if pygame is properly installed
2. On Linux, ensure you have the SDL libraries:
   ```bash
   sudo apt-get install libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev
   ```
3. Try running with display environment variable:
   ```bash
   export DISPLAY=:0  # Linux
   python run.py
   ```

### Slow Performance

**Problem**: Game runs slowly or stutters

**Solutions**:
1. Lower the FPS in `constants.py`
2. Close other applications
3. Ensure you're not running in a virtual machine without GPU support

### Controls Not Working

**Problem**: Arrow keys don't move the snake

**Solutions**:
1. Click on the game window to focus it
2. Try WASD keys as alternative
3. Ensure NumLock is off (arrow keys on numpad require this)

### "No available positions for food spawn" Error

**Problem**: Game crashes with this error

**Cause**: The snake has filled the entire grid

**Solution**: This is actually winning the game! The grid is full.

---

## Running Tests

To run the test suite:

```bash
# Run all tests
pytest tests/ -v

# Run with coverage report
pytest tests/ -v --cov=src --cov-report=term-missing

# Run specific test file
pytest tests/test_snake.py -v
```

---

## System Requirements

### Minimum

- Python 3.9+
- 50 MB RAM
- Any modern CPU
- Display with 640x480 resolution

### Supported Platforms

- Windows 10/11
- macOS 10.14+
- Linux (Ubuntu 18.04+, Debian 10+, Fedora 32+)

---

## Credits

Built with:
- [Python](https://www.python.org/) - Programming language
- [Pygame](https://www.pygame.org/) - Game development library
- [pytest](https://pytest.org/) - Testing framework

---

## Support

If you encounter issues not covered here:

1. Check the [ARCHITECTURE.md](ARCHITECTURE.md) for technical details
2. Review the [SUGGESTIONS.md](SUGGESTIONS.md) for known limitations
3. Open an issue in the project repository
