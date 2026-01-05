"""Rendering module for the Snake game."""

from typing import TYPE_CHECKING

try:
    import pygame
    PYGAME_AVAILABLE = True
except ImportError:
    PYGAME_AVAILABLE = False

from .constants import (
    CELL_SIZE, COLOR_BACKGROUND, COLOR_SNAKE_HEAD, COLOR_SNAKE_BODY,
    COLOR_FOOD, COLOR_TEXT, COLOR_GAME_OVER, WINDOW_WIDTH, WINDOW_HEIGHT
)

if TYPE_CHECKING:
    from .snake import Snake
    from .food import Food


class Renderer:
    """Handles all rendering for the Snake game."""
    
    def __init__(self, surface: "pygame.Surface" = None):
        """Initialize the renderer.
        
        Args:
            surface: The pygame surface to render to.
        """
        if not PYGAME_AVAILABLE:
            raise RuntimeError("pygame is required for rendering")
        
        self.surface = surface
        self.font = None
        self.large_font = None
        self._init_fonts()
    
    def _init_fonts(self) -> None:
        """Initialize fonts for text rendering.
        
        Sets up the standard and large fonts used for displaying
        score and game over text. Fonts are only initialized if
        pygame's font module is already initialized.
        """
        if pygame.font.get_init():
            self.font = pygame.font.Font(None, 36)
            self.large_font = pygame.font.Font(None, 72)
    
    def clear(self) -> None:
        """Clear the screen with background color.
        
        Fills the entire surface with the background color defined
        in constants, effectively erasing all previously drawn content.
        """
        self.surface.fill(COLOR_BACKGROUND)
    
    def draw_snake(self, snake: "Snake") -> None:
        """Draw the snake on the screen.
        
        Args:
            snake: The snake to draw.
        """
        for i, (x, y) in enumerate(snake.body):
            color = COLOR_SNAKE_HEAD if i == 0 else COLOR_SNAKE_BODY
            rect = pygame.Rect(
                x * CELL_SIZE, y * CELL_SIZE,
                CELL_SIZE - 1, CELL_SIZE - 1  # -1 for grid effect
            )
            pygame.draw.rect(self.surface, color, rect)
    
    def draw_food(self, food: "Food") -> None:
        """Draw the food on the screen.
        
        Args:
            food: The food to draw.
        """
        x, y = food.position
        rect = pygame.Rect(
            x * CELL_SIZE, y * CELL_SIZE,
            CELL_SIZE - 1, CELL_SIZE - 1
        )
        pygame.draw.rect(self.surface, COLOR_FOOD, rect)
    
    def draw_score(self, score: int) -> None:
        """Draw the current score on the screen.
        
        Args:
            score: The current score.
        """
        if self.font:
            text = self.font.render(f"Score: {score}", True, COLOR_TEXT)
            self.surface.blit(text, (10, 10))
    
    def draw_game_over(self, score: int) -> None:
        """Draw the game over screen.
        
        Args:
            score: The final score.
        """
        # Semi-transparent overlay
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.surface.blit(overlay, (0, 0))
        
        if self.large_font and self.font:
            # Game Over text
            game_over_text = self.large_font.render("GAME OVER", True, COLOR_GAME_OVER)
            text_rect = game_over_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 40))
            self.surface.blit(game_over_text, text_rect)
            
            # Final score
            score_text = self.font.render(f"Final Score: {score}", True, COLOR_TEXT)
            score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 20))
            self.surface.blit(score_text, score_rect)
            
            # Instructions
            restart_text = self.font.render("Press R to Restart or ESC to Quit", True, COLOR_TEXT)
            restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 60))
            self.surface.blit(restart_text, restart_rect)
