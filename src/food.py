"""Food entity module."""

import random
from typing import Tuple, Set
from .constants import GRID_WIDTH, GRID_HEIGHT


class Food:
    """Represents food in the game that the snake can eat."""
    
    def __init__(self, grid_width: int = GRID_WIDTH, grid_height: int = GRID_HEIGHT):
        """Initialize the food manager.
        
        Args:
            grid_width: Width of the grid in cells.
            grid_height: Height of the grid in cells.
        """
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.position: Tuple[int, int] = (0, 0)
    
    def spawn(self, occupied_positions: Set[Tuple[int, int]]) -> Tuple[int, int]:
        """Spawn food at a random unoccupied position.
        
        Args:
            occupied_positions: Set of positions that are currently occupied.
            
        Returns:
            The new food position.
            
        Raises:
            ValueError: If no valid position is available.
        """
        # Generate all possible positions
        all_positions = {
            (x, y) 
            for x in range(self.grid_width) 
            for y in range(self.grid_height)
        }
        
        # Find available positions
        available = all_positions - occupied_positions
        
        if not available:
            raise ValueError("No available positions for food spawn")
        
        self.position = random.choice(list(available))
        return self.position
    
    def is_eaten(self, head_position: Tuple[int, int]) -> bool:
        """Check if the food has been eaten by the snake.
        
        Args:
            head_position: The position of the snake's head.
            
        Returns:
            True if the food is at the head position.
        """
        return self.position == head_position
    
    def __eq__(self, other: object) -> bool:
        """Check equality based on position.
        
        Args:
            other: Object to compare against. Can be another Food instance
                or a tuple representing a position.
                
        Returns:
            True if positions are equal, False otherwise.
        """
        if isinstance(other, Food):
            return self.position == other.position
        if isinstance(other, tuple):
            return self.position == other
        return False
