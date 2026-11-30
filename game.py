import random

import arcade

from falling_star import FallingStar, create_star_wave
from game_logic import Difficulty, GamePhase, GameSession
from player import Player


WINDOW_WIDTH = 900
WINDOW_HEIGHT = 600
WINDOW_TITLE = "Star Catcher"
BACKGROUND_COLOR = (8, 18, 45)
TEXT_COLOR = (230, 238, 255)
TITLE_COLOR = (255, 220, 95)
STAR_DOT_COLOR = (125, 160, 220)
STAR_RADIUS = 15


class StarCatcherGame(arcade.Window):
    def __init__(self) -> None:
        super().__init__(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
        self.background_color = BACKGROUND_COLOR
        self.session = GameSession()
        self.player = Player(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.stars: list[FallingStar] = []
        self.random_generator = random.Random()
        self.spawn_timer = 0.0
        self.background_stars = self._make_background_stars()

    @staticmethod
    def _make_background_stars() -> list[tuple[float, float, float]]:
        generator = random.Random(7)
        return [
            (
                generator.uniform(0, WINDOW_WIDTH),
                generator.uniform(0, WINDOW_HEIGHT),
                generator.choice((1, 1, 2)),
            )
            for _ in range(55)
        ]

    def _start_game(self, difficulty: Difficulty | None = None) -> None:
        self.session.start(difficulty)
        self.player = Player(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.stars.clear()
        self.spawn_timer = 0.0

    def on_draw(self) -> None:
        self.clear(color=self.background_color)
        self._draw_background()

        if self.session.phase is GamePhase.START:
            self._draw_start_screen()
        elif self.session.phase is GamePhase.PLAYING:
            self._draw_game()
        else:
            self._draw_game_over_screen()

    def _draw_background(self) -> None:
        for x, y, radius in self.background_stars:
            arcade.draw_circle_filled(x, y, radius, STAR_DOT_COLOR)

    def _draw_centered_text(
        self,
        text: str,
        y: float,
        font_size: float,
        color: tuple[int, int, int],
        bold: bool = False,
    ) -> None:
        arcade.draw_text(
            text,
            WINDOW_WIDTH / 2,
            y,
            color,
            font_size=font_size,
            bold=bold,
            anchor_x="center",
            anchor_y="center",
        )

    def _draw_start_screen(self) -> None:
        self._draw_centered_text("STAR CATCHER", 370, 52, TITLE_COLOR, bold=True)
        self._draw_centered_text("Catch the falling stars and protect your lives.", 300, 22, TEXT_COLOR)
        self._draw_centered_text("Move with the arrow keys or A and D.", 250, 18, TEXT_COLOR)
        self._draw_centered_text("Choose difficulty:", 205, 20, TEXT_COLOR)
        self._draw_centered_text("1 - Easy  |  2 - Normal  |  3 - Hard", 175, 20, TITLE_COLOR)
        self._draw_centered_text("Or press ENTER or SPACE for Normal", 145, 16, TEXT_COLOR)

    def _draw_game(self) -> None:
        self.player.draw()
        for star in self.stars:
            star.draw()

        arcade.draw_text(
            f"Score: {self.session.score}",
            22,
            WINDOW_HEIGHT - 34,
            TEXT_COLOR,
            font_size=18,
            anchor_y="center",
        )
        arcade.draw_text(
            f"Level: {self.session.level}",
            WINDOW_WIDTH / 2,
            WINDOW_HEIGHT - 34,
            TITLE_COLOR,
            font_size=18,
            anchor_x="center",
            anchor_y="center",
        )
        arcade.draw_text(
            f"Lives: {self.session.lives}",
            WINDOW_WIDTH - 22,
            WINDOW_HEIGHT - 34,
            TEXT_COLOR,
            font_size=18,
            anchor_x="right",
            anchor_y="center",
        )
        arcade.draw_text(
            f"Difficulty: {self.session.difficulty.value.title()}",
            22,
            WINDOW_HEIGHT - 62,
            TEXT_COLOR,
            font_size=14,
            anchor_y="center",
        )

    def _draw_game_over_screen(self) -> None:
        self._draw_centered_text("GAME OVER", 365, 48, TITLE_COLOR, bold=True)
        self._draw_centered_text(f"Final score: {self.session.score}", 295, 24, TEXT_COLOR)
        self._draw_centered_text(
            "Press ENTER or SPACE to play again",
            220,
            20,
            TEXT_COLOR,
        )

    def on_key_press(self, symbol: int, modifiers: int) -> None:
        del modifiers
        if self.session.phase is not GamePhase.PLAYING:
            if symbol == arcade.key.KEY_1:
                self._start_game(Difficulty.EASY)
            elif symbol == arcade.key.KEY_2:
                self._start_game(Difficulty.NORMAL)
            elif symbol == arcade.key.KEY_3:
                self._start_game(Difficulty.HARD)
            elif symbol in (arcade.key.ENTER, arcade.key.SPACE):
                self._start_game()
            return

        if symbol in (arcade.key.LEFT, arcade.key.A):
            self.player.moving_left = True
        elif symbol in (arcade.key.RIGHT, arcade.key.D):
            self.player.moving_right = True

    def on_key_release(self, symbol: int, modifiers: int) -> None:
        del modifiers
        if symbol in (arcade.key.LEFT, arcade.key.A):
            self.player.moving_left = False
        elif symbol in (arcade.key.RIGHT, arcade.key.D):
            self.player.moving_right = False

    def _spawn_wave(self) -> None:
        self.stars.extend(
            create_star_wave(
                count=self.session.stars_per_wave,
                speed=self.session.falling_speed,
                window_width=WINDOW_WIDTH,
                spawn_y=WINDOW_HEIGHT + STAR_RADIUS,
                generator=self.random_generator,
                radius=STAR_RADIUS,
            )
        )

    def on_update(self, delta_time: float) -> None:
        if self.session.phase is not GamePhase.PLAYING:
            return

        self.player.update(delta_time)
        self.spawn_timer += delta_time
        if self.spawn_timer >= self.session.spawn_interval:
            self.spawn_timer -= self.session.spawn_interval
            self._spawn_wave()

        remaining_stars = []
        for star in self.stars:
            star.speed = self.session.falling_speed
            star.update(delta_time)

            if self.player.catches(star):
                self.session.register_catch()
            elif star.is_off_screen:
                self.session.register_miss()
            else:
                remaining_stars.append(star)

            if self.session.phase is GamePhase.GAME_OVER:
                break

        self.stars = remaining_stars
