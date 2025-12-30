"""Tests for the Snake class."""

import pytest
from src.snake import Snake
from src.constants import (
    DIRECTION_UP, DIRECTION_DOWN, DIRECTION_LEFT, DIRECTION_RIGHT,
    GRID_WIDTH, GRID_HEIGHT, INITIAL_SNAKE_LENGTH
)


class TestSnakeInitialization:
    """Tests for Snake initialization."""
    
    def test_default_initialization(self):
        """Test that snake initializes at center with correct length."""
        snake = Snake()
        assert len(snake) == INITIAL_SNAKE_LENGTH
        assert snake.head == (GRID_WIDTH // 2, GRID_HEIGHT // 2)
        assert snake.direction == DIRECTION_RIGHT
    
    def test_custom_start_position(self):
        """Test snake initialization at custom position."""
        snake = Snake(start_x=10, start_y=5)
        assert snake.head == (10, 5)
        # Body extends to the left
        assert snake.body[1] == (9, 5)
        assert snake.body[2] == (8, 5)
    
    def test_initial_body_structure(self):
        """Test that body is properly structured horizontally."""
        snake = Snake(start_x=10, start_y=10)
        for i, segment in enumerate(snake.body):
            assert segment == (10 - i, 10)


class TestSnakeMovement:
    """Tests for Snake movement."""
    
    def test_move_right(self):
        """Test moving right."""
        snake = Snake(start_x=10, start_y=10)
        snake.direction = DIRECTION_RIGHT
        old_head = snake.head
        snake.move()
        assert snake.head == (old_head[0] + 1, old_head[1])
    
    def test_move_left(self):
        """Test moving left."""
        snake = Snake(start_x=10, start_y=10)
        # First move up to allow left movement
        snake.direction = DIRECTION_UP
        snake.move()
        snake.direction = DIRECTION_LEFT
        old_head = snake.head
        snake.move()
        assert snake.head == (old_head[0] - 1, old_head[1])
    
    def test_move_up(self):
        """Test moving up."""
        snake = Snake(start_x=10, start_y=10)
        snake.direction = DIRECTION_UP
        old_head = snake.head
        snake.move()
        assert snake.head == (old_head[0], old_head[1] - 1)
    
    def test_move_down(self):
        """Test moving down."""
        snake = Snake(start_x=10, start_y=10)
        snake.direction = DIRECTION_DOWN
        old_head = snake.head
        snake.move()
        assert snake.head == (old_head[0], old_head[1] + 1)
    
    def test_length_preserved_after_move(self):
        """Test that length stays the same after moving."""
        snake = Snake()
        initial_length = len(snake)
        snake.move()
        assert len(snake) == initial_length


class TestSnakeDirectionChange:
    """Tests for direction changes."""
    
    def test_valid_direction_change(self):
        """Test changing to a valid direction."""
        snake = Snake()
        snake.direction = DIRECTION_RIGHT
        result = snake.set_direction(DIRECTION_UP)
        assert result is True
        assert snake.direction == DIRECTION_UP
    
    def test_prevent_180_reversal_horizontal(self):
        """Test that horizontal 180-degree reversal is prevented."""
        snake = Snake()
        snake.direction = DIRECTION_RIGHT
        result = snake.set_direction(DIRECTION_LEFT)
        assert result is False
        assert snake.direction == DIRECTION_RIGHT
    
    def test_prevent_180_reversal_vertical(self):
        """Test that vertical 180-degree reversal is prevented."""
        snake = Snake()
        snake.direction = DIRECTION_UP
        result = snake.set_direction(DIRECTION_DOWN)
        assert result is False
        assert snake.direction == DIRECTION_UP
    
    def test_perpendicular_change_allowed(self):
        """Test that perpendicular direction changes are allowed."""
        snake = Snake()
        snake.direction = DIRECTION_RIGHT
        
        assert snake.set_direction(DIRECTION_UP) is True
        assert snake.direction == DIRECTION_UP
        
        assert snake.set_direction(DIRECTION_LEFT) is True
        assert snake.direction == DIRECTION_LEFT


class TestSnakeGrowth:
    """Tests for snake growth."""
    
    def test_grow_increases_length(self):
        """Test that grow() increases snake length after move."""
        snake = Snake()
        initial_length = len(snake)
        snake.grow()
        snake.move()
        assert len(snake) == initial_length + 1
    
    def test_multiple_grows(self):
        """Test multiple consecutive grows."""
        snake = Snake()
        initial_length = len(snake)
        
        for i in range(3):
            snake.grow()
            snake.move()
        
        assert len(snake) == initial_length + 3


class TestSnakeCollisions:
    """Tests for collision detection."""
    
    def test_wall_collision_right(self):
        """Test wall collision on right boundary."""
        snake = Snake(start_x=GRID_WIDTH - 1, start_y=10)
        snake.direction = DIRECTION_RIGHT
        snake.move()
        assert snake.check_wall_collision() is True
    
    def test_wall_collision_left(self):
        """Test wall collision on left boundary."""
        snake = Snake(start_x=0, start_y=10)
        snake.direction = DIRECTION_LEFT
        snake.move()
        assert snake.check_wall_collision() is True
    
    def test_wall_collision_top(self):
        """Test wall collision on top boundary."""
        snake = Snake(start_x=10, start_y=0)
        snake.direction = DIRECTION_UP
        snake.move()
        assert snake.check_wall_collision() is True
    
    def test_wall_collision_bottom(self):
        """Test wall collision on bottom boundary."""
        snake = Snake(start_x=10, start_y=GRID_HEIGHT - 1)
        snake.direction = DIRECTION_DOWN
        snake.move()
        assert snake.check_wall_collision() is True
    
    def test_no_wall_collision_inside_grid(self):
        """Test no wall collision when inside grid."""
        snake = Snake(start_x=10, start_y=10)
        assert snake.check_wall_collision() is False
    
    def test_self_collision(self):
        """Test self collision detection."""
        snake = Snake(start_x=10, start_y=10)
        # Create a snake that's long enough to collide with itself
        snake.body = [(10, 10), (11, 10), (11, 11), (10, 11), (10, 10)]
        # Head at (10, 10) is also in tail
        assert snake.check_self_collision() is True
    
    def test_no_self_collision_short_snake(self):
        """Test no self collision with short snake."""
        snake = Snake()
        assert snake.check_self_collision() is False
    
    def test_custom_grid_wall_collision(self):
        """Test wall collision with custom grid size."""
        snake = Snake(start_x=5, start_y=5)
        snake.direction = DIRECTION_RIGHT
        
        # Move to edge of small grid (5 + 5 moves = 10, which is at edge)
        for _ in range(5):
            snake.move()
        
        assert snake.check_wall_collision(grid_width=10, grid_height=10) is True


class TestSnakeOccupies:
    """Tests for position occupation checking."""
    
    def test_occupies_head_position(self):
        """Test that snake occupies its head position."""
        snake = Snake(start_x=10, start_y=10)
        assert snake.occupies((10, 10)) is True
    
    def test_occupies_body_position(self):
        """Test that snake occupies body positions."""
        snake = Snake(start_x=10, start_y=10)
        assert snake.occupies((9, 10)) is True
        assert snake.occupies((8, 10)) is True
    
    def test_not_occupies_empty_position(self):
        """Test that snake does not occupy empty positions."""
        snake = Snake(start_x=10, start_y=10)
        assert snake.occupies((0, 0)) is False
        assert snake.occupies((20, 20)) is False


class TestSnakeReset:
    """Tests for snake reset functionality."""
    
    def test_reset_restores_initial_state(self):
        """Test that reset restores initial state."""
        snake = Snake(start_x=10, start_y=10)
        
        # Modify state
        for _ in range(5):
            snake.grow()
            snake.move()
        snake.direction = DIRECTION_UP
        
        # Reset
        snake.reset(start_x=10, start_y=10)
        
        assert len(snake) == INITIAL_SNAKE_LENGTH
        assert snake.head == (10, 10)
        assert snake.direction == DIRECTION_RIGHT
    
    def test_reset_default_position(self):
        """Test reset with default position."""
        snake = Snake()
        snake.move()
        snake.reset()
        assert snake.head == (GRID_WIDTH // 2, GRID_HEIGHT // 2)


class TestSnakeProperties:
    """Tests for snake properties."""
    
    def test_head_property(self):
        """Test head property returns first element."""
        snake = Snake(start_x=10, start_y=10)
        assert snake.head == snake.body[0]
    
    def test_tail_property(self):
        """Test tail property returns body without head."""
        snake = Snake(start_x=10, start_y=10)
        assert snake.tail == snake.body[1:]
        assert len(snake.tail) == len(snake) - 1
    
    def test_len_method(self):
        """Test __len__ returns correct length."""
        snake = Snake()
        assert len(snake) == INITIAL_SNAKE_LENGTH
