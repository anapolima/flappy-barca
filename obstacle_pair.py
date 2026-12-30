import random
import pygame
from colors import Colors


class ObstaclePair:
    WIDTH = 22
    GAP_SIZE = 190
    SPEED = 240

    def __init__(self, screen_width, badge, screen_height):
        self.x = float(screen_width)
        self.screen_height = screen_height

        self.badge = badge.image
        self.badge_mask = badge.mask
        self.badge_size = self.badge.get_width()

        self.opening_center_y = random.randint(
            170, screen_height - 170
        )

        opening_top = (
            self.opening_center_y - self.GAP_SIZE // 2
        )
        opening_bottom = (
            self.opening_center_y + self.GAP_SIZE // 2
        )

        self.top_post = pygame.Rect(
            int(self.x),
            0,
            self.WIDTH,
            opening_top
        )

        self.bottom_post = pygame.Rect(
            int(self.x),
            opening_bottom,
            self.WIDTH,
            screen_height - opening_bottom
        )

        self.top_badge_rect = self.badge.get_rect(
            center=(
                int(self.x + self.WIDTH // 2),
                opening_top
            )
        )

        self.bottom_badge_rect = self.badge.get_rect(
            center=(
                int(self.x + self.WIDTH // 2),
                opening_bottom
            )
        )

        self.passed = False

    def update(self, seconds_since_last_frame):
        self.x -= self.SPEED * seconds_since_last_frame

        self.top_post.x = round(self.x)
        self.bottom_post.x = round(self.x)

        self.top_badge_rect.centerx = round(
            self.x + self.WIDTH // 2
        )

        self.bottom_badge_rect.centerx = round(
            self.x + self.WIDTH // 2
        )

    def draw(self, screen):
        pygame.draw.rect(
            screen, Colors.WHITE, self.top_post
        )
        pygame.draw.rect(
            screen, Colors.WHITE, self.bottom_post
        )

        screen.blit(self.badge, self.top_badge_rect)
        screen.blit(self.badge, self.bottom_badge_rect)

    def is_off_screen(self):
        return (
            self.x + self.WIDTH + self.badge_size < 0
        )

    def has_passed(self, player):
        right_edge = (
            self.x + self.WIDTH // 2 + self.badge_size // 2
        )
        return right_edge < player.rect.left

    def collides_with(self, player):
        if self._collides_with_post(player.rect):
            return True

        return self._collides_with_badge(player)

    def _collides_with_post(self, player_rect):
        return (
            self.top_post.colliderect(player_rect)
            or self.bottom_post.colliderect(player_rect)
        )

    def _collides_with_badge(self, player):
        for badge_rect in (
            self.top_badge_rect,
            self.bottom_badge_rect
        ):
            if not player.rect.colliderect(badge_rect):
                continue

            offset = (
                badge_rect.x - player.rect.x,
                badge_rect.y - player.rect.y
            )

            if player.mask.overlap(self.badge_mask, offset):
                return True

        return False
