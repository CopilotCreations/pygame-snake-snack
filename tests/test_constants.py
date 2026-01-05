"""Tests for the constants module."""

import pytest
from src import constants


class TestWindowSettings:
    """Tests for window configuration constants."""
    
    def test_window_dimensions_positive(self):
        """Test that window dimensions are positive.

        Verifies that both WINDOW_WIDTH and WINDOW_HEIGHT constants
        are greater than zero to ensure a valid window can be created.
        """
        assert constants.WINDOW_WIDTH > 0
        assert constants.WINDOW_HEIGHT > 0
    
    def test_cell_size_positive(self):
        """Test that cell size is positive.

        Verifies that CELL_SIZE is greater than zero to ensure
        valid grid cell rendering.
        """
        assert constants.CELL_SIZE > 0
    
    def test_grid_dimensions_calculated_correctly(self):
        """Test that grid dimensions are calculated from window and cell size.

        Verifies that GRID_WIDTH and GRID_HEIGHT are correctly derived
        by dividing window dimensions by cell size using integer division.
        """
        assert constants.GRID_WIDTH == constants.WINDOW_WIDTH // constants.CELL_SIZE
        assert constants.GRID_HEIGHT == constants.WINDOW_HEIGHT // constants.CELL_SIZE
    
    def test_grid_dimensions_positive(self):
        """Test that grid dimensions are positive.

        Verifies that both GRID_WIDTH and GRID_HEIGHT are greater
        than zero to ensure a valid game grid exists.
        """
        assert constants.GRID_WIDTH > 0
        assert constants.GRID_HEIGHT > 0


class TestGameSettings:
    """Tests for game configuration constants."""
    
    def test_fps_positive(self):
        """Test that FPS is positive and reasonable.

        Verifies that FPS is greater than zero and at most 60
        to ensure smooth gameplay without excessive CPU usage.
        """
        assert constants.FPS > 0
        assert constants.FPS <= 60  # Reasonable upper limit
    
    def test_initial_snake_length_positive(self):
        """Test that initial snake length is positive.

        Verifies that INITIAL_SNAKE_LENGTH is greater than zero
        to ensure the snake has at least one segment at game start.
        """
        assert constants.INITIAL_SNAKE_LENGTH > 0


class TestColors:
    """Tests for color constants."""
    
    def test_color_format(self):
        """Test that colors are valid RGB tuples.

        Verifies that all color constants are 3-element tuples
        with each component in the valid RGB range of 0-255.
        """
        colors = [
            constants.COLOR_BACKGROUND,
            constants.COLOR_SNAKE_HEAD,
            constants.COLOR_SNAKE_BODY,
            constants.COLOR_FOOD,
            constants.COLOR_TEXT,
            constants.COLOR_GAME_OVER,
        ]
        
        for color in colors:
            assert isinstance(color, tuple)
            assert len(color) == 3
            assert all(0 <= c <= 255 for c in color)
    
    def test_snake_colors_distinguishable(self):
        """Test that snake head and body colors are different.

        Verifies that COLOR_SNAKE_HEAD and COLOR_SNAKE_BODY are
        distinct to ensure visual differentiation during gameplay.
        """
        assert constants.COLOR_SNAKE_HEAD != constants.COLOR_SNAKE_BODY


class TestDirections:
    """Tests for direction constants."""
    
    def test_direction_format(self):
        """Test that directions are valid vector tuples.

        Verifies that all direction constants are 2-element tuples
        with each component being -1, 0, or 1 for grid-based movement.
        """
        directions = [
            constants.DIRECTION_UP,
            constants.DIRECTION_DOWN,
            constants.DIRECTION_LEFT,
            constants.DIRECTION_RIGHT,
        ]
        
        for direction in directions:
            assert isinstance(direction, tuple)
            assert len(direction) == 2
            assert all(d in (-1, 0, 1) for d in direction)
    
    def test_directions_are_unit_vectors(self):
        """Test that directions are unit vectors (magnitude 1).

        Verifies that each direction has a Manhattan distance of 1,
        ensuring single-cell movement per game tick.
        """
        directions = [
            constants.DIRECTION_UP,
            constants.DIRECTION_DOWN,
            constants.DIRECTION_LEFT,
            constants.DIRECTION_RIGHT,
        ]
        
        for direction in directions:
            magnitude = abs(direction[0]) + abs(direction[1])
            assert magnitude == 1
    
    def test_opposite_directions(self):
        """Test that opposite directions sum to zero.

        Verifies that UP/DOWN and LEFT/RIGHT pairs are true opposites
        by confirming their vector components cancel out.
        """
        assert (
            constants.DIRECTION_UP[0] + constants.DIRECTION_DOWN[0] == 0 and
            constants.DIRECTION_UP[1] + constants.DIRECTION_DOWN[1] == 0
        )
        assert (
            constants.DIRECTION_LEFT[0] + constants.DIRECTION_RIGHT[0] == 0 and
            constants.DIRECTION_LEFT[1] + constants.DIRECTION_RIGHT[1] == 0
        )


class TestGameStates:
    """Tests for game state constants."""
    
    def test_states_are_strings(self):
        """Test that game states are strings.

        Verifies that STATE_RUNNING and STATE_GAME_OVER are string
        types for consistent state comparison operations.
        """
        assert isinstance(constants.STATE_RUNNING, str)
        assert isinstance(constants.STATE_GAME_OVER, str)
    
    def test_states_are_different(self):
        """Test that game states are distinguishable.

        Verifies that STATE_RUNNING and STATE_GAME_OVER have
        different values to ensure correct state machine behavior.
        """
        assert constants.STATE_RUNNING != constants.STATE_GAME_OVER
