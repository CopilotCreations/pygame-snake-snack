"""Game constants and configuration."""

# Window settings
WINDOW_WIDTH = 640
WINDOW_HEIGHT = 480
CELL_SIZE = 20

# Grid dimensions (derived)
GRID_WIDTH = WINDOW_WIDTH // CELL_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // CELL_SIZE

# Game settings
FPS = 10
INITIAL_SNAKE_LENGTH = 3

# Colors (RGB)
COLOR_BACKGROUND = (0, 0, 0)
COLOR_SNAKE_HEAD = (0, 200, 0)
COLOR_SNAKE_BODY = (0, 150, 0)
COLOR_FOOD = (255, 0, 0)
COLOR_TEXT = (255, 255, 255)
COLOR_GAME_OVER = (255, 50, 50)

# Directions
DIRECTION_UP = (0, -1)
DIRECTION_DOWN = (0, 1)
DIRECTION_LEFT = (-1, 0)
DIRECTION_RIGHT = (1, 0)

# Game states
STATE_RUNNING = "running"
STATE_GAME_OVER = "game_over"
