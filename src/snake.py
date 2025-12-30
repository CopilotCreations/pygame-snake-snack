"""Snake entity module."""

from typing import List, Tuple
from .constants import (
    DIRECTION_UP, DIRECTION_DOWN, DIRECTION_LEFT, DIRECTION_RIGHT,
    GRID_WIDTH, GRID_HEIGHT, INITIAL_SNAKE_LENGTH
)


class Snake:
    """Represents the snake in the game.
    
    The snake is stored as an ordered list of grid coordinates where
    index 0 is the head.
    """
    
    def __init__(self, start_x: int = None, start_y: int = None):
        """Initialize the snake at the given position.
        
        Args:
            start_x: Starting x coordinate. Defaults to center of grid.
            start_y: Starting y coordinate. Defaults to center of grid.
        """
        if start_x is None:
            start_x = GRID_WIDTH // 2
        if start_y is None:
            start_y = GRID_HEIGHT // 2
            
        # Create initial snake body
        self.body: List[Tuple[int, int]] = [
            (start_x - i, start_y) for i in range(INITIAL_SNAKE_LENGTH)
        ]
        self.direction: Tuple[int, int] = DIRECTION_RIGHT
        self._grow_pending = False
    
    @property
    def head(self) -> Tuple[int, int]:
        """Get the position of the snake's head."""
        return self.body[0]
    
    @property
    def tail(self) -> List[Tuple[int, int]]:
        """Get the body segments excluding the head."""
        return self.body[1:]
    
    def set_direction(self, new_direction: Tuple[int, int]) -> bool:
        """Set a new direction if valid (prevents 180-degree reversal).
        
        Args:
            new_direction: The new direction vector (dx, dy).
            
        Returns:
            True if direction was changed, False if invalid.
        """
        # Prevent 180-degree reversal
        if (new_direction[0] + self.direction[0] == 0 and
            new_direction[1] + self.direction[1] == 0):
            return False
        
        self.direction = new_direction
        return True
    
    def move(self) -> Tuple[int, int]:
        """Move the snake one step in the current direction.
        
        Returns:
            The new head position.
        """
        head_x, head_y = self.head
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)
        
        # Insert new head at the beginning
        self.body.insert(0, new_head)
        
        # Remove tail unless growth is pending
        if self._grow_pending:
            self._grow_pending = False
        else:
            self.body.pop()
        
        return new_head
    
    def grow(self) -> None:
        """Mark the snake to grow by one segment on next move."""
        self._grow_pending = True
    
    def check_self_collision(self) -> bool:
        """Check if the snake's head collides with its body.
        
        Returns:
            True if collision detected, False otherwise.
        """
        return self.head in self.tail
    
    def check_wall_collision(self, grid_width: int = GRID_WIDTH, 
                             grid_height: int = GRID_HEIGHT) -> bool:
        """Check if the snake's head is outside the grid boundaries.
        
        Args:
            grid_width: Width of the grid in cells.
            grid_height: Height of the grid in cells.
            
        Returns:
            True if collision detected, False otherwise.
        """
        x, y = self.head
        return x < 0 or x >= grid_width or y < 0 or y >= grid_height
    
    def occupies(self, position: Tuple[int, int]) -> bool:
        """Check if the snake occupies a given position.
        
        Args:
            position: The (x, y) position to check.
            
        Returns:
            True if the snake occupies the position.
        """
        return position in self.body
    
    def __len__(self) -> int:
        """Return the length of the snake."""
        return len(self.body)
    
    def reset(self, start_x: int = None, start_y: int = None) -> None:
        """Reset the snake to initial state.
        
        Args:
            start_x: Starting x coordinate. Defaults to center of grid.
            start_y: Starting y coordinate. Defaults to center of grid.
        """
        if start_x is None:
            start_x = GRID_WIDTH // 2
        if start_y is None:
            start_y = GRID_HEIGHT // 2
            
        self.body = [
            (start_x - i, start_y) for i in range(INITIAL_SNAKE_LENGTH)
        ]
        self.direction = DIRECTION_RIGHT
        self._grow_pending = False
