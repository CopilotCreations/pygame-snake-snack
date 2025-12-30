# Snake Game Architecture

## Overview

This document describes the architecture of the Snake game, a classic arcade game built with Python and Pygame. The game follows a modular design with clear separation of concerns.

## Project Structure

```
pygame-snake-snack/
├── run.py                # Application entry point
├── requirements.txt      # Python dependencies
├── .env.example          # Example environment configuration
├── .gitignore            # Git ignore patterns
│
├── .github/workflows/    # CI/CD pipeline
│   └── ci.yml            # GitHub Actions workflow
│
├── src/                  # Source code
│   ├── __init__.py       # Package initialization
│   ├── constants.py      # Game configuration constants
│   ├── snake.py          # Snake entity class
│   ├── food.py           # Food entity class
│   ├── renderer.py       # Rendering logic
│   └── game.py           # Main game loop and state management
│
├── tests/                # Test suite
│   ├── __init__.py
│   ├── test_snake.py     # Snake class tests
│   ├── test_food.py      # Food class tests
│   ├── test_constants.py # Constants tests
│   └── test_game.py      # Game class tests
│
└── docs/                 # Documentation
    ├── ARCHITECTURE.md   # This file
    ├── USAGE.md          # User guide
    └── SUGGESTIONS.md    # Future improvements
```

## Core Components

### 1. Constants (`src/constants.py`)

Centralized configuration for the entire game:

- **Window Settings**: `WINDOW_WIDTH`, `WINDOW_HEIGHT`, `CELL_SIZE`
- **Grid Dimensions**: `GRID_WIDTH`, `GRID_HEIGHT` (derived from window/cell size)
- **Game Settings**: `FPS`, `INITIAL_SNAKE_LENGTH`
- **Colors**: RGB tuples for all visual elements
- **Directions**: Unit vectors for movement (`DIRECTION_UP`, etc.)
- **States**: Game state identifiers (`STATE_RUNNING`, `STATE_GAME_OVER`)

### 2. Snake Entity (`src/snake.py`)

The `Snake` class represents the player-controlled snake:

#### Data Structure
```python
body: List[Tuple[int, int]]  # Ordered list of grid coordinates
direction: Tuple[int, int]    # Current movement vector
_grow_pending: bool           # Flag for pending growth
```

#### Key Methods
- `move()`: Advances the snake one cell in the current direction
- `set_direction(new_direction)`: Changes direction with 180° reversal prevention
- `grow()`: Marks the snake to grow on next move
- `check_self_collision()`: Detects head-body collision
- `check_wall_collision()`: Detects boundary collision
- `occupies(position)`: Checks if snake occupies a position
- `reset()`: Restores initial state

### 3. Food Entity (`src/food.py`)

The `Food` class manages food spawning and collision:

#### Data Structure
```python
grid_width: int       # Grid width for spawn bounds
grid_height: int      # Grid height for spawn bounds
position: Tuple[int, int]  # Current food position
```

#### Key Methods
- `spawn(occupied_positions)`: Places food in an unoccupied cell
- `is_eaten(head_position)`: Checks if food was eaten

### 4. Renderer (`src/renderer.py`)

The `Renderer` class handles all Pygame drawing:

#### Methods
- `clear()`: Clears screen with background color
- `draw_snake(snake)`: Renders snake body segments
- `draw_food(food)`: Renders food item
- `draw_score(score)`: Displays current score
- `draw_game_over(score)`: Renders game over overlay

### 5. Game Controller (`src/game.py`)

The `Game` class orchestrates the entire game:

#### State Machine
```
┌─────────────┐     collision     ┌──────────────┐
│   RUNNING   │ ────────────────> │  GAME_OVER   │
└─────────────┘                   └──────────────┘
       ^                                 │
       │          press 'R'              │
       └─────────────────────────────────┘
```

#### Game Loop Pattern
```
1. handle_input()   - Process keyboard events
2. update()         - Update game state
3. render()         - Draw current frame
4. clock.tick(FPS)  - Maintain consistent framerate
```

## Design Patterns

### 1. Entity-Component Pattern
Entities (Snake, Food) encapsulate their own data and behavior.

### 2. Game Loop Pattern
Standard frame-based update cycle with fixed timestep.

### 3. State Machine
Simple two-state machine for game flow control.

### 4. Separation of Concerns
- **Constants**: Configuration
- **Entities**: Data and behavior
- **Renderer**: Display logic
- **Game**: Orchestration

## Data Flow

```
User Input
    │
    ▼
┌─────────────────┐
│  handle_input() │ ──> Updates snake.direction
└─────────────────┘
    │
    ▼
┌─────────────────┐
│    update()     │
│  ┌───────────┐  │
│  │ snake.move│  │
│  └───────────┘  │
│  ┌───────────┐  │
│  │check food │──┼──> score++, snake.grow(), food.spawn()
│  └───────────┘  │
│  ┌───────────┐  │
│  │ collision │──┼──> state = GAME_OVER
│  └───────────┘  │
└─────────────────┘
    │
    ▼
┌─────────────────┐
│    render()     │ ──> Draw to screen
└─────────────────┘
```

## Coordinate System

- **Origin**: Top-left corner (0, 0)
- **X-axis**: Increases rightward
- **Y-axis**: Increases downward
- **Grid-based**: All positions in cell units, not pixels

```
(0,0) ────────────────> X (GRID_WIDTH-1)
  │
  │     Grid Cell (x,y)
  │     Pixel position: (x * CELL_SIZE, y * CELL_SIZE)
  │
  ▼
  Y (GRID_HEIGHT-1)
```

## Testing Strategy

### Unit Tests
Each module has comprehensive unit tests:
- `test_snake.py`: Movement, collision, growth, direction changes
- `test_food.py`: Spawning, eaten detection, edge cases
- `test_constants.py`: Configuration validation
- `test_game.py`: State management, game flow

### Headless Mode
The `Game` class supports `headless=True` for testing without display:
```python
game = Game(headless=True)
game.reset()
game.update()  # Test game logic without rendering
```

### Coverage Target
Minimum 75% code coverage required for CI to pass.

## Dependencies

| Package | Purpose |
|---------|---------|
| pygame | Game rendering and input handling |
| pytest | Test framework |
| pytest-cov | Coverage reporting |

## Performance Considerations

- **Frame Rate**: Fixed at 10 FPS (configurable via `FPS` constant)
- **Collision Detection**: O(n) where n is snake length
- **Food Spawning**: O(grid_size) for finding available positions
- **Memory**: Snake body stored as list of tuples (minimal overhead)

## Extensibility Points

1. **New Game States**: Add states in `constants.py` and handlers in `Game`
2. **Power-ups**: Extend `Food` class with different types
3. **Obstacles**: New entity class similar to `Food`
4. **Sound**: Add sound manager to `Game` class
5. **Levels**: Add level configuration to `constants.py`
