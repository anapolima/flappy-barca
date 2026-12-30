import pygame
from resource_path import asset_path


class AssetManager:
    PLAYER_SIZE = 64
    BADGE_SIZE = 44

    def __init__(self, window_size):
        self.window_size = window_size
        self.home_background = None
        self.players = {}
        self.player_masks = {}
        self.badges = {}
        self.stadiums = {}

    def preload(self, player_names, opponent_names):
        self.home_background = self._load_scaled(
            asset_path("home", "background.jpeg"), self.window_size
        )

        self.stadiums["barcelona"] = self._load_scaled(
            asset_path("barcelona", "stadium.png"), self.window_size
        )

        for name in opponent_names:
            self.stadiums[name] = self._load_scaled(
                asset_path("opponents", name, "stadium.png"), self.window_size
            )
            self.badges[name] = self._load_badge(name)

        for name in player_names:
            path = asset_path("barcelona", "players", f"{name}.png")
            image = self._load_scaled(
                path, (self.PLAYER_SIZE, self.PLAYER_SIZE), alpha=True
            )
            self.players[name] = image
            self.player_masks[name] = pygame.mask.from_surface(image)

    def get_player(self, name):
        return self.players[name], self.player_masks[name]

    def get_badge(self, name):
        return self.badges[name]

    def get_stadium(self, name):
        return self.stadiums[name]

    def _load_badge(self, name):
        path = asset_path("opponents", name, "badge.png")
        image = self._load_scaled(
            path, (self.BADGE_SIZE, self.BADGE_SIZE), alpha=True
        )
        return image, pygame.mask.from_surface(image)

    def _load_scaled(self, path, size, alpha=False):
        image = pygame.image.load(path)
        image = image.convert_alpha() if alpha else image.convert()
        return pygame.transform.smoothscale(image, size)
