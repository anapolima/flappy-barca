import pygame
from resource_path import asset_path


class Player:
    BASE_GRAVITY = 1200  # pixels per second squared at 79 kg
    REFERENCE_WEIGHT = 79
    MAX_GRAVITY_VARIATION = 0.20
    MIN_WEIGHT = 68
    MAX_WEIGHT = 90
    JUMP_VELOCITY = -420  # pixels per second

    def __init__(self, name, player_data, assets, x=150, y=300):
        self.assets = assets
        self.mask = None
        self.image = None
        self.path = None
        self.name = None
        self.set_player(name, player_data)
        self.rect = self.image.get_rect(topleft=(x, y))

        self.velocity_y = 0.0

    @property
    def gravity(self):
        weight_difference = self.weight - self.REFERENCE_WEIGHT
        largest_weight_range = max(
            self.REFERENCE_WEIGHT - self.MIN_WEIGHT,
            self.MAX_WEIGHT - self.REFERENCE_WEIGHT,
        )
        normalized_weight_offset = weight_difference / largest_weight_range
        bounded_weight_offset = max(-1, min(1, normalized_weight_offset))

        gravity_multiplier = (
            1 + self.MAX_GRAVITY_VARIATION * bounded_weight_offset
        )
        return self.BASE_GRAVITY * gravity_multiplier

    def set_player(self, name, player_data):
        self.name = name
        self.weight = player_data.weight
        self.display_name = player_data.display_name
        self.path = self._get_path(name)
        self.image, self.mask = self.assets.get_player(name)
        if hasattr(self, "rect"):
            self.rect.size = self.image.get_size()

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def jump(self):
        self.velocity_y = self.JUMP_VELOCITY

    def update(self, seconds_since_last_frame):
        self.velocity_y += self.gravity * seconds_since_last_frame
        self.rect.y += round(self.velocity_y * seconds_since_last_frame)

    def _get_path(self, name):
        return asset_path("barcelona", "players", f"{name}.png")

