from pygame.surface import Surface
from pygame import font

from src.game.state_management import GameState
from src.configs import *
from src.utils.coord_utils import place_elements_offset

class ScoreScreen:
    def __init__(self,
                 screen: Surface,
                 game_state: GameState):
        self._screen = screen
        self._game_state = game_state
        self.start_x, self.start_y = place_elements_offset(
            SCREEN_WIDTH,
            SCREEN_HEIGHT,
            200, 
            200,
            0.25,
            0.05
        )
        font.init()
        self.font = font.Font(None, 36)
        self.overlay_font = font.Font(None, 72)

    def draw_scores(self):
        score_text = "SCORE: " + str(self._game_state.points)
        score_surface = self.font.render(score_text, True, Colors.WHITE)
        self._screen.blit(score_surface, (self.start_x, self.start_y))

        highscore_text = "HIGHSCORE: "+str(self._game_state.highscore)
        hs_surface = self.font.render(highscore_text, True, Colors.WHITE)
        self._screen.blit(hs_surface, (self.start_x + 300, self.start_y))

        lives_text = "LIVES: " + str(self._game_state.lives)
        lives_surface = self.font.render(lives_text, True, Colors.WHITE)
        self._screen.blit(lives_surface, (self.start_x + 600, self.start_y))

    def draw_pause_overlay(self):
        text = self.overlay_font.render("PAUSED", True, Colors.YELLOW)
        rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self._screen.blit(text, rect)

    def draw_game_over(self):
        game_over_text = self.overlay_font.render("GAME OVER", True, Colors.RED)
        game_over_rect = game_over_text.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40)
        )
        self._screen.blit(game_over_text, game_over_rect)

        score_text = self.font.render(
            f"FINAL SCORE: {self._game_state.points}", True, Colors.WHITE
        )
        score_rect = score_text.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20)
        )
        self._screen.blit(score_text, score_rect)
