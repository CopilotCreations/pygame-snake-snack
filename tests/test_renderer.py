"""Tests for the Renderer class."""

import pytest
from unittest.mock import Mock, patch, MagicMock


class TestRendererInitialization:
    """Tests for Renderer initialization."""
    
    def test_renderer_requires_pygame(self):
        """Test that renderer raises error without pygame.

        Verifies that a RuntimeError is raised when attempting to create
        a Renderer instance without pygame available.
        """
        with patch.dict('sys.modules', {'pygame': None}):
            # Import inside to test the module behavior
            with patch('src.renderer.PYGAME_AVAILABLE', False):
                from src.renderer import Renderer
                with pytest.raises(RuntimeError, match="pygame is required"):
                    Renderer(None)
    
    def test_renderer_with_mock_surface(self):
        """Test renderer initialization with mocked surface.

        Verifies that renderer correctly stores the surface and
        initializes fonts when provided a valid mock surface.
        """
        with patch('src.renderer.pygame') as mock_pygame:
            mock_pygame.font.get_init.return_value = True
            mock_pygame.font.Font.return_value = Mock()
            
            from src.renderer import Renderer
            mock_surface = Mock()
            renderer = Renderer(mock_surface)
            
            assert renderer.surface == mock_surface
            assert renderer.font is not None


class TestRendererDrawing:
    """Tests for Renderer drawing methods."""
    
    @pytest.fixture
    def mock_renderer(self):
        """Create a renderer with mocked pygame.

        Yields:
            tuple: A tuple containing (Renderer, mock_pygame) for use in tests.
        """
        with patch('src.renderer.pygame') as mock_pygame:
            mock_pygame.font.get_init.return_value = True
            mock_pygame.font.Font.return_value = Mock()
            mock_pygame.Rect = Mock(return_value=Mock())
            mock_pygame.draw.rect = Mock()
            mock_pygame.Surface = Mock(return_value=Mock())
            
            from src.renderer import Renderer
            mock_surface = Mock()
            mock_surface.fill = Mock()
            mock_surface.blit = Mock()
            
            renderer = Renderer(mock_surface)
            renderer.font = Mock()
            renderer.font.render = Mock(return_value=Mock(get_rect=Mock(return_value=Mock())))
            renderer.large_font = Mock()
            renderer.large_font.render = Mock(return_value=Mock(get_rect=Mock(return_value=Mock())))
            
            yield renderer, mock_pygame
    
    def test_clear(self, mock_renderer):
        """Test clear method fills surface with background color.

        Args:
            mock_renderer: Fixture providing mocked renderer and pygame.
        """
        renderer, mock_pygame = mock_renderer
        from src.constants import COLOR_BACKGROUND
        
        renderer.clear()
        
        renderer.surface.fill.assert_called_once_with(COLOR_BACKGROUND)
    
    def test_draw_snake(self, mock_renderer):
        """Test draw_snake draws all segments.

        Args:
            mock_renderer: Fixture providing mocked renderer and pygame.
        """
        renderer, mock_pygame = mock_renderer
        from src.snake import Snake
        
        snake = Snake(start_x=10, start_y=10)
        renderer.draw_snake(snake)
        
        # Should draw rectangle for each segment
        assert mock_pygame.draw.rect.call_count == len(snake.body)
    
    def test_draw_food(self, mock_renderer):
        """Test draw_food draws food at correct position.

        Args:
            mock_renderer: Fixture providing mocked renderer and pygame.
        """
        renderer, mock_pygame = mock_renderer
        from src.food import Food
        
        food = Food()
        food.position = (5, 5)
        renderer.draw_food(food)
        
        mock_pygame.draw.rect.assert_called()
    
    def test_draw_score(self, mock_renderer):
        """Test draw_score renders score text.

        Args:
            mock_renderer: Fixture providing mocked renderer and pygame.
        """
        renderer, mock_pygame = mock_renderer
        
        renderer.draw_score(42)
        
        renderer.font.render.assert_called_once()
        renderer.surface.blit.assert_called()
    
    def test_draw_score_without_font(self, mock_renderer):
        """Test draw_score handles missing font gracefully.

        Args:
            mock_renderer: Fixture providing mocked renderer and pygame.
        """
        renderer, mock_pygame = mock_renderer
        renderer.font = None
        
        renderer.draw_score(42)  # Should not raise
    
    def test_draw_game_over(self, mock_renderer):
        """Test draw_game_over renders game over screen.

        Args:
            mock_renderer: Fixture providing mocked renderer and pygame.
        """
        renderer, mock_pygame = mock_renderer
        
        renderer.draw_game_over(100)
        
        # Should render multiple text elements
        assert renderer.large_font.render.call_count >= 1
        assert renderer.surface.blit.call_count >= 1


class TestRendererConstants:
    """Tests for renderer color constants usage."""
    
    def test_snake_colors_used(self):
        """Test that correct snake colors are defined in renderer.

        Verifies that the snake head and body colors imported in the
        renderer module match the constants defined in constants.py.
        """
        from src.renderer import COLOR_SNAKE_HEAD, COLOR_SNAKE_BODY
        from src.constants import COLOR_SNAKE_HEAD as CONST_HEAD, COLOR_SNAKE_BODY as CONST_BODY
        
        assert COLOR_SNAKE_HEAD == CONST_HEAD
        assert COLOR_SNAKE_BODY == CONST_BODY
    
    def test_food_color_used(self):
        """Test that correct food color is defined.

        Verifies that the food color imported in the renderer module
        matches the constant defined in constants.py.
        """
        from src.renderer import COLOR_FOOD
        from src.constants import COLOR_FOOD as CONST_FOOD
        
        assert COLOR_FOOD == CONST_FOOD
