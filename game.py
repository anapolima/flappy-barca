import pygame

from match import Match
from obstacle_pair import ObstaclePair
from player import Player
from window import Window


class Game:
    MATCH_INTERVAL = 10_000 # 10 seconds in milliseconds
    OBSTACLE_SPAWN_INTERVAL = 1.8

    def __init__(self):
        pygame.display.set_caption("Flappy Barça")

        self.window = Window()
        self.window.preload_assets(
            Match.AVAILABLE_PLAYERS, Match.AVAILABLE_OPPONENTS
        )
        self.running = True
        self.game_started = False

        self.match = None
        self.player = None
        self.jump_pending = False
        self.last_match_time = 0

        self.obstacles = []
        self.obstacle_spawn_timer = 0
        self.score = 0
        self.is_game_over = False
        self.frozen_frame = None

        self.clock = pygame.time.Clock()

    def start(self):
        while self.running:
            seconds_since_last_frame = self.clock.tick(60) / 1000

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE and self.is_game_over:
                        self.restart()
                        self.game_started = False
                    elif event.key in (pygame.K_SPACE, pygame.K_UP):
                        if self.is_game_over:
                            self.restart()

                        self.game_started = True
                        self.request_player_jump()

            if self.is_game_over:
                self.window.game_over(self.frozen_frame)
            elif not self.game_started:
                self.window.home()
            else:
                self.playing(seconds_since_last_frame)

            pygame.display.flip()

        pygame.quit()

    def playing(self, seconds_since_last_frame):
        current_time = pygame.time.get_ticks()

        if (
            self.match is None
            or current_time - self.last_match_time >= self.MATCH_INTERVAL
        ):
            self._create_match()
            self.last_match_time = current_time

        out_of_bounds = False
        if self.player is not None:
            self.player.update(seconds_since_last_frame)
            if self.jump_pending:
                self.player.jump()
                self.jump_pending = False
            out_of_bounds = (
                self.player.rect.top < 0
                or self.player.rect.bottom > self.window.HEIGHT
            )

        self._update_obstacles(seconds_since_last_frame)
        self.window.playing(
            self.match, self.player, self.obstacles, self.score
        )

        if out_of_bounds or any(
            obstacle.collides_with(self.player)
            for obstacle in self.obstacles
        ):
            self.is_game_over = True
            self.frozen_frame = self.window.capture_frame()

    def restart(self):
        self.match = None
        self.player = None
        self.jump_pending = False
        self.last_match_time = 0
        self.obstacles.clear()
        self.obstacle_spawn_timer = 0
        self.score = 0
        self.is_game_over = False
        self.frozen_frame = None

    def _create_match(self):
        self.match = Match(self.window.assets)

        if self.player is None:
            self.player = Player(
                self.match.player_name,
                self.match.player_data,
                self.window.assets,
            )
        else:
            self.player.set_player(
                self.match.player_name, self.match.player_data
            )

        print(f"Adversário: {self.match.opponent.name}")
        print(f"Jogador: {self.player.name}")
        print(f"Estádio: {self.match.stadium}")

    def request_player_jump(self):
        if self.player is None:
            self.jump_pending = True
        else:
            self.player.jump()

    def _spawn_obstacle(self):
        obstacle = ObstaclePair(
            screen_width=self.window.WIDTH,
            badge=self.match.opponent.badge,
            screen_height=self.window.HEIGHT
        )
        self.obstacles.append(obstacle)

    def _update_obstacles(self, seconds_since_last_frame):
        self.obstacle_spawn_timer += seconds_since_last_frame

        if self.obstacle_spawn_timer >= self.OBSTACLE_SPAWN_INTERVAL:
            self._spawn_obstacle()
            self.obstacle_spawn_timer = 0

        for obstacle in self.obstacles:
            obstacle.update(seconds_since_last_frame)

            if not obstacle.passed and obstacle.has_passed(self.player):
                obstacle.passed = True
                points = 2 if self.match.is_home else 1
                if self.player.name == "catculer":
                    points *= 2
                self.score += points

        self.obstacles = [
            obstacle
            for obstacle in self.obstacles
            if not obstacle.is_off_screen()
        ]
