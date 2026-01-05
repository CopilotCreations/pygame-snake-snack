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
        """Test that snake initializes at center with correct length.

        Verifies that a newly created Snake object has the correct initial
        snake length, starts at the center of the grid, and faces right.
        """
        snake = Snake()
        assert len(snake) == INITIAL_SNAKE_LENGTH
        assert snake.head == (GRID_WIDTH // 2, GRID_HEIGHT // 2)
        assert snake.direction == DIRECTION_RIGHT
    
    def test_custom_start_position(self):
        """Test snake initialization at custom position.

        Verifies that the snake can be initialized at a custom starting
        position and that the body extends horizontally to the left.
        """
        snake = Snake(start_x=10, start_y=5)
        assert snake.head == (10, 5)
        # Body extends to the left
        assert snake.body[1] == (9, 5)
        assert snake.body[2] == (8, 5)
    
    def test_initial_body_structure(self):
        """Test that body is properly structured horizontally.

        Verifies that each body segment is positioned correctly in a
        horizontal line extending left from the head position.
        """
        snake = Snake(start_x=10, start_y=10)
        for i, segment in enumerate(snake.body):
            assert segment == (10 - i, 10)


class TestSnakeMovement:
    """Tests for Snake movement."""
    
    def test_move_right(self):
        """Test moving right.

        Verifies that moving right increments the x-coordinate of the
        snake's head by one while keeping y-coordinate unchanged.
        """
        snake = Snake(start_x=10, start_y=10)
        snake.direction = DIRECTION_RIGHT
        old_head = snake.head
        snake.move()
        assert snake.head == (old_head[0] + 1, old_head[1])
    
    def test_move_left(self):
        """Test moving left.

        Verifies that moving left decrements the x-coordinate of the
        snake's head by one. First moves up to allow valid left movement.
        """
        snake = Snake(start_x=10, start_y=10)
        # First move up to allow left movement
        snake.direction = DIRECTION_UP
        snake.move()
        snake.direction = DIRECTION_LEFT
        old_head = snake.head
        snake.move()
        assert snake.head == (old_head[0] - 1, old_head[1])
    
    def test_move_up(self):
        """Test moving up.

        Verifies that moving up decrements the y-coordinate of the
        snake's head by one while keeping x-coordinate unchanged.
        """
        snake = Snake(start_x=10, start_y=10)
        snake.direction = DIRECTION_UP
        old_head = snake.head
        snake.move()
        assert snake.head == (old_head[0], old_head[1] - 1)
    
    def test_move_down(self):
        """Test moving down.

        Verifies that moving down increments the y-coordinate of the
        snake's head by one while keeping x-coordinate unchanged.
        """
        snake = Snake(start_x=10, start_y=10)
        snake.direction = DIRECTION_DOWN
        old_head = snake.head
        snake.move()
        assert snake.head == (old_head[0], old_head[1] + 1)
    
    def test_length_preserved_after_move(self):
        """Test that length stays the same after moving.

        Verifies that moving the snake does not change its length when
        it has not consumed any food.
        """
        snake = Snake()
        initial_length = len(snake)
        snake.move()
        assert len(snake) == initial_length


class TestSnakeDirectionChange:
    """Tests for direction changes."""
    
    def test_valid_direction_change(self):
        """Test changing to a valid direction.

        Verifies that changing to a perpendicular direction succeeds
        and returns True.
        """
        snake = Snake()
        snake.direction = DIRECTION_RIGHT
        result = snake.set_direction(DIRECTION_UP)
        assert result is True
        assert snake.direction == DIRECTION_UP
    
    def test_prevent_180_reversal_horizontal(self):
        """Test that horizontal 180-degree reversal is prevented.

        Verifies that attempting to reverse from right to left is blocked
        and the direction remains unchanged.
        """
        snake = Snake()
        snake.direction = DIRECTION_RIGHT
        result = snake.set_direction(DIRECTION_LEFT)
        assert result is False
        assert snake.direction == DIRECTION_RIGHT
    
    def test_prevent_180_reversal_vertical(self):
        """Test that vertical 180-degree reversal is prevented.

        Verifies that attempting to reverse from up to down is blocked
        and the direction remains unchanged.
        """
        snake = Snake()
        snake.direction = DIRECTION_UP
        result = snake.set_direction(DIRECTION_DOWN)
        assert result is False
        assert snake.direction == DIRECTION_UP
    
    def test_perpendicular_change_allowed(self):
        """Test that perpendicular direction changes are allowed.

        Verifies that the snake can change direction to any perpendicular
        direction (e.g., right to up, then up to left).
        """
        snake = Snake()
        snake.direction = DIRECTION_RIGHT
        
        assert snake.set_direction(DIRECTION_UP) is True
        assert snake.direction == DIRECTION_UP
        
        assert snake.set_direction(DIRECTION_LEFT) is True
        assert snake.direction == DIRECTION_LEFT


class TestSnakeGrowth:
    """Tests for snake growth."""
    
    def test_grow_increases_length(self):
        """Test that grow() increases snake length after move.

        Verifies that calling grow() followed by move() results in the
        snake being one segment longer than before.
        """
        snake = Snake()
        initial_length = len(snake)
        snake.grow()
        snake.move()
        assert len(snake) == initial_length + 1
    
    def test_multiple_grows(self):
        """Test multiple consecutive grows.

        Verifies that calling grow() multiple times results in the snake
        growing by the correct total amount.
        """
        snake = Snake()
        initial_length = len(snake)
        
        for i in range(3):
            snake.grow()
            snake.move()
        
        assert len(snake) == initial_length + 3


class TestSnakeCollisions:
    """Tests for collision detection."""
    
    def test_wall_collision_right(self):
        """Test wall collision on right boundary.

        Verifies that the snake detects a wall collision when moving
        past the right edge of the grid.
        """
        snake = Snake(start_x=GRID_WIDTH - 1, start_y=10)
        snake.direction = DIRECTION_RIGHT
        snake.move()
        assert snake.check_wall_collision() is True
    
    def test_wall_collision_left(self):
        """Test wall collision on left boundary.

        Verifies that the snake detects a wall collision when moving
        past the left edge of the grid.
        """
        snake = Snake(start_x=0, start_y=10)
        snake.direction = DIRECTION_LEFT
        snake.move()
        assert snake.check_wall_collision() is True
    
    def test_wall_collision_top(self):
        """Test wall collision on top boundary.

        Verifies that the snake detects a wall collision when moving
        past the top edge of the grid.
        """
        snake = Snake(start_x=10, start_y=0)
        snake.direction = DIRECTION_UP
        snake.move()
        assert snake.check_wall_collision() is True
    
    def test_wall_collision_bottom(self):
        """Test wall collision on bottom boundary.

        Verifies that the snake detects a wall collision when moving
        past the bottom edge of the grid.
        """
        snake = Snake(start_x=10, start_y=GRID_HEIGHT - 1)
        snake.direction = DIRECTION_DOWN
        snake.move()
        assert snake.check_wall_collision() is True
    
    def test_no_wall_collision_inside_grid(self):
        """Test no wall collision when inside grid.

        Verifies that a snake positioned inside the grid boundaries
        does not trigger a wall collision.
        """
        snake = Snake(start_x=10, start_y=10)
        assert snake.check_wall_collision() is False
    
    def test_self_collision(self):
        """Test self collision detection.

        Verifies that the snake detects a collision when its head
        occupies the same position as part of its body.
        """
        snake = Snake(start_x=10, start_y=10)
        # Create a snake that's long enough to collide with itself
        snake.body = [(10, 10), (11, 10), (11, 11), (10, 11), (10, 10)]
        # Head at (10, 10) is also in tail
        assert snake.check_self_collision() is True
    
    def test_no_self_collision_short_snake(self):
        """Test no self collision with short snake.

        Verifies that a snake that is too short to collide with itself
        does not trigger a self-collision.
        """
        snake = Snake()
        assert snake.check_self_collision() is False
    
    def test_custom_grid_wall_collision(self):
        """Test wall collision with custom grid size.

        Verifies that wall collision detection works correctly when
        using a custom grid size smaller than the default.
        """
        snake = Snake(start_x=5, start_y=5)
        snake.direction = DIRECTION_RIGHT
        
        # Move to edge of small grid (5 + 5 moves = 10, which is at edge)
        for _ in range(5):
            snake.move()
        
        assert snake.check_wall_collision(grid_width=10, grid_height=10) is True


class TestSnakeOccupies:
    """Tests for position occupation checking."""
    
    def test_occupies_head_position(self):
        """Test that snake occupies its head position.

        Verifies that the occupies() method returns True for the
        position of the snake's head.
        """
        snake = Snake(start_x=10, start_y=10)
        assert snake.occupies((10, 10)) is True
    
    def test_occupies_body_position(self):
        """Test that snake occupies body positions.

        Verifies that the occupies() method returns True for positions
        occupied by the snake's body segments.
        """
        snake = Snake(start_x=10, start_y=10)
        assert snake.occupies((9, 10)) is True
        assert snake.occupies((8, 10)) is True
    
    def test_not_occupies_empty_position(self):
        """Test that snake does not occupy empty positions.

        Verifies that the occupies() method returns False for positions
        not occupied by any part of the snake.
        """
        snake = Snake(start_x=10, start_y=10)
        assert snake.occupies((0, 0)) is False
        assert snake.occupies((20, 20)) is False


class TestSnakeReset:
    """Tests for snake reset functionality."""
    
    def test_reset_restores_initial_state(self):
        """Test that reset restores initial state.

        Verifies that calling reset() restores the snake to its initial
        length, position, and direction after modifications.
        """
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
        """Test reset with default position.

        Verifies that calling reset() without arguments restores the
        snake to the default center position of the grid.
        """
        snake = Snake()
        snake.move()
        snake.reset()
        assert snake.head == (GRID_WIDTH // 2, GRID_HEIGHT // 2)


class TestSnakeProperties:
    """Tests for snake properties."""
    
    def test_head_property(self):
        """Test head property returns first element.

        Verifies that the head property correctly returns the first
        element of the snake's body list.
        """
        snake = Snake(start_x=10, start_y=10)
        assert snake.head == snake.body[0]
    
    def test_tail_property(self):
        """Test tail property returns body without head.

        Verifies that the tail property returns all body segments
        except the head and has the correct length.
        """
        snake = Snake(start_x=10, start_y=10)
        assert snake.tail == snake.body[1:]
        assert len(snake.tail) == len(snake) - 1
    
    def test_len_method(self):
        """Test __len__ returns correct length.

        Verifies that the __len__ method returns the correct number
        of segments in the snake's body.
        """
        snake = Snake()
        assert len(snake) == INITIAL_SNAKE_LENGTH
