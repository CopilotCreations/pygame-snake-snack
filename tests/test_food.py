"""Tests for the Food class."""

import pytest
from src.food import Food
from src.constants import GRID_WIDTH, GRID_HEIGHT


class TestFoodInitialization:
    """Tests for Food initialization."""
    
    def test_default_initialization(self):
        """Test food initializes with default grid dimensions."""
        food = Food()
        assert food.grid_width == GRID_WIDTH
        assert food.grid_height == GRID_HEIGHT
        assert food.position == (0, 0)
    
    def test_custom_grid_dimensions(self):
        """Test food initialization with custom grid dimensions."""
        food = Food(grid_width=10, grid_height=10)
        assert food.grid_width == 10
        assert food.grid_height == 10


class TestFoodSpawn:
    """Tests for food spawning."""
    
    def test_spawn_returns_position(self):
        """Test that spawn returns a valid position."""
        food = Food(grid_width=10, grid_height=10)
        position = food.spawn(set())
        assert isinstance(position, tuple)
        assert len(position) == 2
    
    def test_spawn_within_grid(self):
        """Test that food spawns within grid boundaries."""
        food = Food(grid_width=10, grid_height=10)
        for _ in range(20):  # Multiple spawns to test randomness
            position = food.spawn(set())
            x, y = position
            assert 0 <= x < 10
            assert 0 <= y < 10
    
    def test_spawn_avoids_occupied_positions(self):
        """Test that food never spawns on occupied positions."""
        food = Food(grid_width=5, grid_height=5)
        occupied = {(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)}
        
        for _ in range(50):  # Multiple spawns
            position = food.spawn(occupied)
            assert position not in occupied
    
    def test_spawn_updates_position(self):
        """Test that spawn updates the food's position attribute."""
        food = Food(grid_width=10, grid_height=10)
        position = food.spawn(set())
        assert food.position == position
    
    def test_spawn_no_available_positions_raises_error(self):
        """Test that spawn raises error when no positions available."""
        food = Food(grid_width=2, grid_height=2)
        # Occupy all 4 positions
        occupied = {(0, 0), (0, 1), (1, 0), (1, 1)}
        
        with pytest.raises(ValueError, match="No available positions"):
            food.spawn(occupied)
    
    def test_spawn_single_available_position(self):
        """Test spawn when only one position is available."""
        food = Food(grid_width=2, grid_height=2)
        # Occupy 3 out of 4 positions
        occupied = {(0, 0), (0, 1), (1, 0)}
        
        position = food.spawn(occupied)
        assert position == (1, 1)


class TestFoodEaten:
    """Tests for food eaten detection."""
    
    def test_is_eaten_when_head_at_food(self):
        """Test that food is eaten when head is at food position."""
        food = Food()
        food.position = (5, 5)
        assert food.is_eaten((5, 5)) is True
    
    def test_not_eaten_when_head_elsewhere(self):
        """Test that food is not eaten when head is elsewhere."""
        food = Food()
        food.position = (5, 5)
        assert food.is_eaten((5, 6)) is False
        assert food.is_eaten((0, 0)) is False
        assert food.is_eaten((10, 10)) is False


class TestFoodEquality:
    """Tests for food equality comparison."""
    
    def test_equality_with_same_position(self):
        """Test equality between foods with same position."""
        food1 = Food()
        food1.position = (5, 5)
        food2 = Food()
        food2.position = (5, 5)
        assert food1 == food2
    
    def test_inequality_with_different_position(self):
        """Test inequality between foods with different positions."""
        food1 = Food()
        food1.position = (5, 5)
        food2 = Food()
        food2.position = (6, 6)
        assert food1 != food2
    
    def test_equality_with_tuple(self):
        """Test equality comparison with tuple."""
        food = Food()
        food.position = (5, 5)
        assert food == (5, 5)
        assert food != (6, 6)
    
    def test_equality_with_other_types(self):
        """Test equality with non-comparable types."""
        food = Food()
        food.position = (5, 5)
        assert food != "not a food"
        assert food != 5
        assert food != [5, 5]


class TestFoodRandomness:
    """Tests for food spawn randomness."""
    
    def test_spawn_produces_varied_positions(self):
        """Test that multiple spawns produce different positions."""
        food = Food(grid_width=20, grid_height=20)
        positions = set()
        
        for _ in range(100):
            position = food.spawn(set())
            positions.add(position)
        
        # With 400 possible positions and 100 spawns, we should see variety
        assert len(positions) > 1
