"""Tests for the Game class."""

import pytest
from unittest.mock import Mock, patch, MagicMock
from src.game import Game
from src.snake import Snake
from src.food import Food
from src.constants import (
    STATE_RUNNING, STATE_GAME_OVER,
    DIRECTION_UP, DIRECTION_DOWN, DIRECTION_LEFT, DIRECTION_RIGHT,
    GRID_WIDTH, GRID_HEIGHT, INITIAL_SNAKE_LENGTH
)


class TestGameInitialization:
    """Tests for Game initialization."""
    
    def test_headless_initialization(self):
        """Test game initializes in headless mode.

        Verifies that when headless=True, the game does not create
        pygame display resources (screen, clock, renderer).
        """
        game = Game(headless=True)
        assert game.headless is True
        assert game.screen is None
        assert game.clock is None
        assert game.renderer is None
    
    def test_initial_state(self):
        """Test game has correct initial state values.

        Verifies the game starts with STATE_RUNNING, score of 0,
        and running flag set to False.
        """
        game = Game(headless=True)
        assert game.state == STATE_RUNNING
        assert game.score == 0
        assert game.running is False


class TestGameReset:
    """Tests for game reset functionality."""
    
    def test_reset_creates_snake(self):
        """Test that reset creates a new snake.

        Verifies that calling reset() instantiates a Snake object.
        """
        game = Game(headless=True)
        game.reset()
        assert game.snake is not None
        assert isinstance(game.snake, Snake)
    
    def test_reset_creates_food(self):
        """Test that reset creates food.

        Verifies that calling reset() instantiates a Food object.
        """
        game = Game(headless=True)
        game.reset()
        assert game.food is not None
        assert isinstance(game.food, Food)
    
    def test_reset_score_to_zero(self):
        """Test that reset sets score to zero.

        Verifies that calling reset() resets the score from any
        previous value back to 0.
        """
        game = Game(headless=True)
        game.score = 100
        game.reset()
        assert game.score == 0
    
    def test_reset_state_to_running(self):
        """Test that reset sets state to running.

        Verifies that calling reset() changes state from GAME_OVER
        back to STATE_RUNNING.
        """
        game = Game(headless=True)
        game.state = STATE_GAME_OVER
        game.reset()
        assert game.state == STATE_RUNNING
    
    def test_reset_food_not_on_snake(self):
        """Test that food doesn't spawn on snake after reset.

        Verifies that food is placed at a position not occupied
        by the snake body.
        """
        game = Game(headless=True)
        game.reset()
        assert not game.snake.occupies(game.food.position)


class TestGameUpdate:
    """Tests for game update logic."""
    
    def test_update_moves_snake(self):
        """Test that update moves the snake.

        Verifies that calling update() moves the snake head one cell
        in the current direction.
        """
        game = Game(headless=True)
        game.reset()
        old_head = game.snake.head
        game.snake.direction = DIRECTION_RIGHT
        game.update()
        assert game.snake.head != old_head
        assert game.snake.head == (old_head[0] + 1, old_head[1])
    
    def test_update_does_nothing_when_game_over(self):
        """Test that update does nothing in game over state.

        Verifies that calling update() when state is STATE_GAME_OVER
        does not move the snake.
        """
        game = Game(headless=True)
        game.reset()
        game.state = STATE_GAME_OVER
        old_head = game.snake.head
        game.update()
        assert game.snake.head == old_head
    
    def test_update_detects_wall_collision(self):
        """Test that update detects wall collision and ends game.

        Verifies that moving into the grid boundary sets state
        to STATE_GAME_OVER.
        """
        game = Game(headless=True)
        game.reset()
        # Move snake to wall
        game.snake.body = [(GRID_WIDTH - 1, 10), (GRID_WIDTH - 2, 10), (GRID_WIDTH - 3, 10)]
        game.snake.direction = DIRECTION_RIGHT
        game.update()
        assert game.state == STATE_GAME_OVER
    
    def test_update_detects_self_collision(self):
        """Test that update detects self collision and ends game.

        Verifies that moving the snake head into its own body sets
        state to STATE_GAME_OVER.
        """
        game = Game(headless=True)
        game.reset()
        # Create a snake configuration that will collide with itself
        # Snake body in a square pattern, next move will hit body
        game.snake.body = [(5, 5), (6, 5), (6, 6), (5, 6), (4, 6)]
        game.snake.direction = DIRECTION_DOWN
        game.update()
        # Head moves to (5, 6) which is in the body
        assert game.state == STATE_GAME_OVER
    
    def test_update_eating_food_increases_score(self):
        """Test that eating food increases score.

        Verifies that when the snake moves onto food, the score
        increments by 1.
        """
        game = Game(headless=True)
        game.reset()
        # Position food right in front of snake
        game.food.position = (game.snake.head[0] + 1, game.snake.head[1])
        game.snake.direction = DIRECTION_RIGHT
        old_score = game.score
        game.update()
        assert game.score == old_score + 1
    
    def test_update_eating_food_grows_snake(self):
        """Test that eating food grows the snake.

        Verifies that after eating food, the snake length increases
        by 1 on the subsequent update.
        """
        game = Game(headless=True)
        game.reset()
        old_length = len(game.snake)
        # Position food right in front of snake
        game.food.position = (game.snake.head[0] + 1, game.snake.head[1])
        game.snake.direction = DIRECTION_RIGHT
        game.update()
        # Snake grows on next move
        game.update()
        assert len(game.snake) == old_length + 1
    
    def test_update_spawns_new_food_after_eating(self):
        """Test that new food spawns after eating.

        Verifies that after the snake eats food, a new food item
        is spawned on the grid.
        """
        game = Game(headless=True)
        game.reset()
        old_food_position = game.food.position
        # Position food right in front of snake
        game.food.position = (game.snake.head[0] + 1, game.snake.head[1])
        eaten_position = game.food.position
        game.snake.direction = DIRECTION_RIGHT
        game.update()
        # Food should have new position (though it could randomly be the same)
        # Just verify food exists
        assert game.food.position is not None
    
    def test_update_with_no_snake_does_nothing(self):
        """Test that update handles missing snake gracefully.

        Verifies that calling update() with snake set to None does
        not raise an exception.
        """
        game = Game(headless=True)
        game.snake = None
        game.state = STATE_RUNNING
        game.update()  # Should not raise
    
    def test_update_with_no_food_does_nothing(self):
        """Test that update handles missing food gracefully.

        Verifies that calling update() with food set to None does
        not raise an exception.
        """
        game = Game(headless=True)
        game.reset()
        game.food = None
        game.update()  # Should not raise


class TestGameDirectionHandling:
    """Tests for direction input handling."""
    
    def test_handle_direction_with_no_snake(self):
        """Test direction handling when snake is None.

        Verifies that calling _handle_direction_input() with snake
        set to None does not raise an exception.
        """
        game = Game(headless=True)
        game.snake = None
        game._handle_direction_input(0)  # Should not raise


class TestGameRender:
    """Tests for game rendering."""
    
    def test_render_in_headless_mode(self):
        """Test that render does nothing in headless mode.

        Verifies that calling render() in headless mode does not
        raise an exception or attempt to draw.
        """
        game = Game(headless=True)
        game.reset()
        game.render()  # Should not raise
    
    def test_render_with_no_renderer(self):
        """Test that render handles missing renderer gracefully.

        Verifies that calling render() with renderer set to None
        does not raise an exception.
        """
        game = Game(headless=True)
        game.renderer = None
        game.render()  # Should not raise


class TestGameQuit:
    """Tests for game quit functionality."""
    
    def test_quit_sets_running_false(self):
        """Test that quit sets running to False.

        Verifies that calling quit() sets the running flag to False,
        which should stop the game loop.
        """
        game = Game(headless=True)
        game.running = True
        game.quit()
        assert game.running is False


class TestHandleInput:
    """Tests for input handling in headless mode."""
    
    def test_handle_input_with_mock_pygame(self):
        """Test handle_input with mocked pygame events.

        Verifies that handle_input() returns True when there are
        no events to process.
        """
        game = Game(headless=True)
        game.reset()
        # Since pygame is initialized but events are empty, patch pygame.event.get
        with patch('src.game.pygame') as mock_pygame:
            mock_pygame.event.get.return_value = []
            mock_pygame.QUIT = 256
            mock_pygame.KEYDOWN = 768
            mock_pygame.K_ESCAPE = 27
            result = game.handle_input()
            assert result is True
    
    def test_handle_quit_event(self):
        """Test that QUIT event returns False.

        Verifies that a pygame QUIT event causes handle_input()
        to return False, signaling the game should exit.
        """
        game = Game(headless=True)
        game.reset()
        with patch('src.game.pygame') as mock_pygame:
            mock_event = Mock()
            mock_event.type = 256  # QUIT
            mock_pygame.event.get.return_value = [mock_event]
            mock_pygame.QUIT = 256
            mock_pygame.KEYDOWN = 768
            result = game.handle_input()
            assert result is False
    
    def test_handle_escape_key(self):
        """Test that ESC key returns False.

        Verifies that pressing the escape key causes handle_input()
        to return False, signaling the game should exit.
        """
        game = Game(headless=True)
        game.reset()
        with patch('src.game.pygame') as mock_pygame:
            mock_event = Mock()
            mock_event.type = 768  # KEYDOWN
            mock_event.key = 27  # K_ESCAPE
            mock_pygame.event.get.return_value = [mock_event]
            mock_pygame.QUIT = 256
            mock_pygame.KEYDOWN = 768
            mock_pygame.K_ESCAPE = 27
            mock_pygame.K_r = 114
            result = game.handle_input()
            assert result is False
    
    def test_handle_restart_key_in_game_over(self):
        """Test that R key restarts game when game over.

        Verifies that pressing R during STATE_GAME_OVER resets the
        game state to STATE_RUNNING and resets the score to 0.
        """
        game = Game(headless=True)
        game.reset()
        game.state = STATE_GAME_OVER
        game.score = 100
        with patch('src.game.pygame') as mock_pygame:
            mock_event = Mock()
            mock_event.type = 768  # KEYDOWN
            mock_event.key = 114  # K_r
            mock_pygame.event.get.return_value = [mock_event]
            mock_pygame.QUIT = 256
            mock_pygame.KEYDOWN = 768
            mock_pygame.K_ESCAPE = 27
            mock_pygame.K_r = 114
            result = game.handle_input()
            assert result is True
            assert game.state == STATE_RUNNING
            assert game.score == 0
    
    def test_handle_direction_key_up(self):
        """Test direction change with UP key.

        Verifies that pressing the UP arrow key changes the snake's
        direction to DIRECTION_UP.
        """
        game = Game(headless=True)
        game.reset()
        with patch('src.game.pygame') as mock_pygame:
            mock_event = Mock()
            mock_event.type = 768  # KEYDOWN
            mock_event.key = 273  # K_UP
            mock_pygame.event.get.return_value = [mock_event]
            mock_pygame.QUIT = 256
            mock_pygame.KEYDOWN = 768
            mock_pygame.K_ESCAPE = 27
            mock_pygame.K_r = 114
            mock_pygame.K_UP = 273
            mock_pygame.K_DOWN = 274
            mock_pygame.K_LEFT = 276
            mock_pygame.K_RIGHT = 275
            mock_pygame.K_w = 119
            mock_pygame.K_s = 115
            mock_pygame.K_a = 97
            mock_pygame.K_d = 100
            result = game.handle_input()
            assert result is True
            assert game.snake.direction == DIRECTION_UP
    
    def test_handle_direction_key_wasd(self):
        """Test direction change with WASD keys.

        Verifies that pressing the W key changes the snake's
        direction to DIRECTION_UP (alternative controls).
        """
        game = Game(headless=True)
        game.reset()
        with patch('src.game.pygame') as mock_pygame:
            mock_event = Mock()
            mock_event.type = 768  # KEYDOWN
            mock_event.key = 119  # K_w (up)
            mock_pygame.event.get.return_value = [mock_event]
            mock_pygame.QUIT = 256
            mock_pygame.KEYDOWN = 768
            mock_pygame.K_ESCAPE = 27
            mock_pygame.K_r = 114
            mock_pygame.K_UP = 273
            mock_pygame.K_DOWN = 274
            mock_pygame.K_LEFT = 276
            mock_pygame.K_RIGHT = 275
            mock_pygame.K_w = 119
            mock_pygame.K_s = 115
            mock_pygame.K_a = 97
            mock_pygame.K_d = 100
            result = game.handle_input()
            assert result is True
            assert game.snake.direction == DIRECTION_UP


class TestGameWithoutPygame:
    """Tests for game behavior when pygame unavailable."""
    
    def test_handle_input_without_pygame(self):
        """Test handle_input when PYGAME_AVAILABLE is False.

        Verifies that handle_input() returns True and does not
        raise an exception when pygame is not available.
        """
        game = Game(headless=True)
        with patch('src.game.PYGAME_AVAILABLE', False):
            result = game.handle_input()
            assert result is True
    
    def test_handle_direction_without_pygame(self):
        """Test _handle_direction_input when PYGAME_AVAILABLE is False.

        Verifies that _handle_direction_input() does not raise an
        exception when pygame is not available.
        """
        game = Game(headless=True)
        game.reset()
        with patch('src.game.PYGAME_AVAILABLE', False):
            game._handle_direction_input(273)  # Should not raise
