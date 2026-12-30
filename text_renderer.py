import pygame


class TextRenderer:
    def __init__(self, window_width):
        self.window_width = window_width

    def display_text(self, screen, text, position):
        text_rect = text.get_rect(
            center=(self.window_width // 2, position)
        )
        screen.blit(text, text_rect)

    def render_text_outline(
        self, font, text, text_color, outline_color,
        outline_width=2
    ):
        text_surface = font.render(text, True, text_color)
        outline_surface = font.render(text, True, outline_color)

        width = text_surface.get_width() + outline_width * 2
        height = text_surface.get_height() + outline_width * 2

        surface = pygame.Surface(
            (width, height), pygame.SRCALPHA
        )

        for dx in range(-outline_width, outline_width + 1):
            for dy in range(-outline_width, outline_width + 1):
                if dx * dx + dy * dy <= outline_width * outline_width:
                    surface.blit(
                        outline_surface,
                        (outline_width + dx, outline_width + dy)
                    )

        surface.blit(
            text_surface,
            (outline_width, outline_width)
        )

        return surface
