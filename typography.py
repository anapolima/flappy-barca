import pygame
from resource_path import asset_path


class Typography:
    EXTRA_BOLD = asset_path("fonts", "extrabold.otf")
    SEMI_BOLD = asset_path("fonts", "semibold.otf")

    def __init__(self):
        self.Title = pygame.font.Font(self.EXTRA_BOLD, 85)
        self.Instruction = pygame.font.Font(self.SEMI_BOLD, 30)
        self.HomeNote = pygame.font.Font(self.SEMI_BOLD, 22)
        self.Subtitle = pygame.font.Font(self.SEMI_BOLD, 48)
        self.SubtitleExtraBold = pygame.font.Font(self.EXTRA_BOLD, 54)
