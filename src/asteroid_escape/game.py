"""Main game logic for the sliding puzzle."""

import pygame
import sys
from grid import Grid
from renderer import Renderer
from config import *


class Game:
    """Main game class that handles the game loop and events."""
    
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Sliding Puzzle Game")
        self.clock = pygame.time.Clock()
        
        self.grid = Grid(GRID_SIZE)
        self.renderer = Renderer(self.screen)
        self.running = True
        self.game_won = False
    
    def handle_events(self):
        """Handle pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_r:
                    self._reset_game()
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left mouse button
                    self._handle_mouse_click(event.pos)
    
    def _handle_mouse_click(self, mouse_pos):
        """Handle mouse click on the grid."""
        if self.game_won:
            return
        
        row, col = self.renderer.get_clicked_tile(mouse_pos, self.grid)
        
        if row != -1 and col != -1:  # Valid tile clicked
            if self.grid.move_tile(row, col):
                # Check if puzzle is solved after the move
                if self.grid.is_solved():
                    self.game_won = True
    
    def _reset_game(self):
        """Reset the game to start over."""
        self.grid.reset()
        self.game_won = False
    
    def update(self):
        """Update game state."""
        # In this simple game, most logic is event-driven
        # You could add animations or other time-based updates here
        pass
    
    def draw(self):
        """Draw the current game state."""
        self.renderer.draw_background()
        self.renderer.draw_title()
        self.renderer.draw_grid(self.grid)

        if self.game_won:
            self.renderer.draw_win_message()
        
        pygame.display.flip()
    
    def run(self):
        """Main game loop."""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()
