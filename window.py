import pygame

from colors import Colors
from asset_manager import AssetManager
from text_renderer import TextRenderer
from typography import Typography


class Window:
    WIDTH = 800
    HEIGHT = 600

    def __init__(self):
        self.screen = pygame.display.set_mode(
            (self.WIDTH, self.HEIGHT)
        )

        self.typography = Typography()
        self.text_renderer = TextRenderer(self.WIDTH)
        self.assets = AssetManager((self.WIDTH, self.HEIGHT))

    def preload_assets(self, player_names, opponent_names):
        self.assets.preload(player_names, opponent_names)

    def home(self):
        self.screen.blit(self.assets.home_background, (0, 0))

        title = self.text_renderer.render_text_outline(
            self.typography.Title,
            "FLAPPY BARÇA",
            Colors.BLUE,
            Colors.YELLOW,
            4
        )

        subtitle = self.typography.SubtitleExtraBold.render(
            "SOM-HI", True, Colors.YELLOW
        )

        instruction = self.typography.Instruction.render(
            "Pressione espaço ou ↑ para começar e voar",
            True,
            Colors.WHITE
        )
        self.text_renderer.display_text(self.screen, title, 100)
        self.text_renderer.display_text(self.screen, subtitle, 495)
        self.text_renderer.display_text(self.screen, instruction, 550)
        self._draw_rules()

    def _draw_rules(self):
        rules = (
            "Jogo em casa: 2 pontos por obstáculo",
            "Jogo away: 1 ponto por obstáculo",
            "Cat Culer: pontuação em dobro",
            "O peso do jogador altera a gravidade",
        )
        rendered_rules = [
            self.typography.HomeNote.render(rule, True, Colors.WHITE)
            for rule in rules
        ]
        line_gap = 8
        content_height = sum(line.get_height() for line in rendered_rules)
        content_height += line_gap * (len(rendered_rules) - 1)
        panel_width = max(line.get_width() for line in rendered_rules) + 90
        panel = pygame.Surface(
            (panel_width, content_height + 40), pygame.SRCALPHA
        )
        panel.fill(Colors.TRANSLUSCID_BLACK)
        panel_rect = panel.get_rect(center=(self.WIDTH // 2, 385))
        self.screen.blit(panel, panel_rect)

        y = panel_rect.centery - content_height // 2
        for rendered in rendered_rules:
            self.screen.blit(
                rendered, rendered.get_rect(centerx=panel_rect.centerx, y=y)
            )
            y += rendered.get_height() + line_gap

    def playing(self, match, player, obstacles, score):
        self._set_in_game_background(match.stadium)

        for obstacle in obstacles:
            obstacle.draw(self.screen)

        player.draw(self.screen)
        self._draw_player_info(player)
        self._draw_score(score)

    def game_over(self, frozen_frame):
        if frozen_frame is not None:
            self.screen.blit(frozen_frame, (0, 0))

        message = self.text_renderer.render_text_outline(
            self.typography.SubtitleExtraBold,
            "GAME OVER",
            Colors.WHITE,
            Colors.RED,
            3
        )

        instruction = self.typography.Instruction.render(
            "press Esc to exit",
            True,
            Colors.WHITE
        )

        self.text_renderer.display_text(
            self.screen, message, self.HEIGHT // 2
        )
        self.text_renderer.display_text(
            self.screen, instruction, self.HEIGHT // 2 + 55
        )

    def capture_frame(self):
        return self.screen.copy()

    def _draw_score(self, score):
        rendered_score = self.text_renderer.render_text_outline(
            self.typography.SubtitleExtraBold,
            str(score),
            Colors.WHITE,
            Colors.BLUE,
            3
        )
        self.text_renderer.display_text(self.screen, rendered_score, 55)

    def _draw_player_info(self, player):
        name = self.text_renderer.render_text_outline(
            self.typography.HomeNote,
            player.display_name,
            Colors.WHITE,
            Colors.BLUE,
            2,
        )

        weight = self.text_renderer.render_text_outline(
            self.typography.HomeNote,
            f"{player.weight} kg",
            Colors.YELLOW,
            Colors.BLUE,
            2,
        )

        self.screen.blit(name, (18, 16))
        self.screen.blit(weight, (20, 40))

    def _set_in_game_background(self, background):
        self.screen.blit(background, (0, 0))
