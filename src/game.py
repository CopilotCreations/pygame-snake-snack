"""Main game module containing the game loop and state management."""

from typing import Optional

try:
    import pygame
    PYGAME_AVAILABLE = True
except ImportError:
    PYGAME_AVAILABLE = False

from .snake import Snake
from .food import Food
from .constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS, STATE_RUNNING, STATE_GAME_OVER,
    DIRECTION_UP, DIRECTION_DOWN, DIRECTION_LEFT, DIRECTION_RIGHT,
    GRID_WIDTH, GRID_HEIGHT
)


class Game:
    """Main game class managing the game loop and state."""
    
    def __init__(self, headless: bool = False):
        """Initialize the game.
        
        Args:
            headless: If True, run without display (for testing).
        """
        self.headless = headless
        self.screen: Optional["pygame.Surface"] = None
        self.clock: Optional["pygame.time.Clock"] = None
        self.renderer = None
        
        # Game entities
        self.snake: Optional[Snake] = None
        self.food: Optional[Food] = None
        
        # Game state
        self.state = STATE_RUNNING
        self.score = 0
        self.running = False
        
        if not headless:
            self._init_pygame()
    
    def _init_pygame(self) -> None:
        """Initialize pygame and create the window.
        
        Raises:
            RuntimeError: If pygame is not available.
        """
        if not PYGAME_AVAILABLE:
            raise RuntimeError("pygame is required to run the game")
        
        pygame.init()
        pygame.display.set_caption("Snake Game")
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        
        # Import renderer here to avoid circular imports
        from .renderer import Renderer
        self.renderer = Renderer(self.screen)
    
    def reset(self) -> None:
        """Reset the game to initial state.
        
        Creates a new snake and food, resets the score to zero, and sets
        the game state to running.
        """
        self.snake = Snake()
        self.food = Food(GRID_WIDTH, GRID_HEIGHT)
        self.food.spawn(set(self.snake.body))
        self.score = 0
        self.state = STATE_RUNNING
    
    def handle_input(self) -> bool:
        """Handle input events.
        
        Returns:
            False if the game should quit, True otherwise.
        """
        if not PYGAME_AVAILABLE:
            return True
            
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
                
                if self.state == STATE_GAME_OVER:
                    if event.key == pygame.K_r:
                        self.reset()
                else:
                    self._handle_direction_input(event.key)
        
        return True
    
    def _handle_direction_input(self, key: int) -> None:
        """Handle direction change input.
        
        Args:
            key: The pygame key code.
        """
        if not PYGAME_AVAILABLE or self.snake is None:
            return
            
        direction_map = {
            pygame.K_UP: DIRECTION_UP,
            pygame.K_DOWN: DIRECTION_DOWN,
            pygame.K_LEFT: DIRECTION_LEFT,
            pygame.K_RIGHT: DIRECTION_RIGHT,
            pygame.K_w: DIRECTION_UP,
            pygame.K_s: DIRECTION_DOWN,
            pygame.K_a: DIRECTION_LEFT,
            pygame.K_d: DIRECTION_RIGHT,
        }
        
        if key in direction_map:
            self.snake.set_direction(direction_map[key])
    
    def update(self) -> None:
        """Update the game state for one frame.
        
        Moves the snake, checks for food collision, handles growth and
        scoring, and checks for game over conditions (wall or self collision).
        """
        if self.state != STATE_RUNNING or self.snake is None or self.food is None:
            return
        
        # Move the snake
        self.snake.move()
        
        # Check for food collision
        if self.food.is_eaten(self.snake.head):
            self.snake.grow()
            self.score += 1
            self.food.spawn(set(self.snake.body))
        
        # Check for game over conditions
        if self.snake.check_wall_collision() or self.snake.check_self_collision():
            self.state = STATE_GAME_OVER
    
    def render(self) -> None:
        """Render the current game state.
        
        Draws the snake, food, score, and game over screen if applicable.
        Does nothing in headless mode.
        """
        if self.headless or self.renderer is None:
            return
        
        self.renderer.clear()
        
        if self.snake:
            self.renderer.draw_snake(self.snake)
        if self.food:
            self.renderer.draw_food(self.food)
        
        self.renderer.draw_score(self.score)
        
        if self.state == STATE_GAME_OVER:
            self.renderer.draw_game_over(self.score)
        
        pygame.display.flip()
    
    def run(self) -> int:
        """Run the main game loop.
        
        Returns:
            The final score when the game ends.
        """
        self.reset()
        self.running = True
        
        while self.running:
            if not self.handle_input():
                self.running = False
                break
            
            self.update()
            self.render()
            
            if self.clock:
                self.clock.tick(FPS)
        
        if not self.headless and PYGAME_AVAILABLE:
            pygame.quit()
        
        return self.score
    
    def quit(self) -> None:
        """Clean up and quit the game.
        
        Stops the game loop and calls pygame.quit() if not in headless mode.
        """
        self.running = False
        if not self.headless and PYGAME_AVAILABLE:
            pygame.quit()
