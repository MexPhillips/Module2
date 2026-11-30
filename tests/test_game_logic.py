import random
import unittest

from falling_star import FallingStar, create_star_wave
from game_logic import (
    BASE_FALLING_SPEED,
    Difficulty,
    GamePhase,
    GameSession,
    STARTING_LIVES,
)
from player import Player


class PlayerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.player = Player(window_width=900, window_height=600)

    def test_player_stops_at_both_screen_edges(self) -> None:
        self.player.moving_left = True
        self.player.update(10)
        self.assertEqual(self.player.center_x, self.player.width / 2)

        self.player.moving_left = False
        self.player.moving_right = True
        self.player.update(10)
        self.assertEqual(
            self.player.center_x,
            self.player.window_width - self.player.width / 2,
        )

    def test_player_moves_in_the_requested_direction(self) -> None:
        starting_x = self.player.center_x
        self.player.moving_right = True
        self.player.update(0.1)
        self.assertGreater(self.player.center_x, starting_x)

    def test_player_catches_a_star_inside_the_basket(self) -> None:
        star = FallingStar(self.player.center_x, self.player.top, speed=100)
        self.assertTrue(self.player.catches(star))

    def test_player_does_not_catch_a_star_far_away(self) -> None:
        star = FallingStar(self.player.right + 100, self.player.top + 100, speed=100)
        self.assertFalse(self.player.catches(star))

    def test_player_does_not_catch_a_star_passing_a_basket_corner(self) -> None:
        offset = 0.8 * 15
        star = FallingStar(
            self.player.right + offset,
            self.player.top + offset,
            speed=100,
            radius=15,
        )
        self.assertFalse(self.player.catches(star))


class FallingStarTests(unittest.TestCase):
    def test_star_falls_and_is_removed_after_leaving_the_screen(self) -> None:
        star = FallingStar(center_x=100, center_y=10, speed=100, radius=5)
        star.update(0.2)
        self.assertEqual(star.center_y, -10)
        self.assertTrue(star.is_off_screen)

    def test_star_is_not_off_screen_while_part_of_it_is_visible(self) -> None:
        star = FallingStar(center_x=100, center_y=4, speed=100, radius=5)
        self.assertFalse(star.is_off_screen)

    def test_star_wave_spawns_requested_count_within_screen_bounds(self) -> None:
        stars = create_star_wave(
            count=3,
            speed=245,
            window_width=900,
            spawn_y=615,
            generator=random.Random(7),
            radius=15,
        )

        self.assertEqual(len(stars), 3)
        for star in stars:
            self.assertGreaterEqual(star.center_x, star.radius)
            self.assertLessEqual(star.center_x, 900 - star.radius)
            self.assertEqual(star.center_y, 615)
            self.assertEqual(star.speed, 245)


class GameSessionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.session = GameSession()
        self.session.start()

    def test_catches_increase_score_and_level(self) -> None:
        for _ in range(5):
            self.session.register_catch()

        self.assertEqual(self.session.score, 5)
        self.assertEqual(self.session.level, 2)

    def test_difficulty_increases_speed_and_adds_stars(self) -> None:
        starting_speed = self.session.falling_speed
        starting_interval = self.session.spawn_interval

        for _ in range(15):
            self.session.register_catch()

        self.assertEqual(self.session.level, 4)
        self.assertGreater(self.session.falling_speed, starting_speed)
        self.assertLess(self.session.spawn_interval, starting_interval)
        self.assertEqual(self.session.stars_per_wave, 2)

    def test_misses_reduce_lives_and_end_the_game(self) -> None:
        self.session.register_miss()
        self.session.register_miss()
        self.assertEqual(self.session.lives, STARTING_LIVES - 2)

        self.session.register_miss()
        self.assertEqual(self.session.lives, 0)
        self.assertIs(self.session.phase, GamePhase.GAME_OVER)

    def test_restart_resets_score_lives_and_phase(self) -> None:
        self.session.register_catch()
        self.session.register_miss()
        self.session.start()

        self.assertEqual(self.session.score, 0)
        self.assertEqual(self.session.lives, STARTING_LIVES)
        self.assertEqual(self.session.falling_speed, BASE_FALLING_SPEED)
        self.assertIs(self.session.phase, GamePhase.PLAYING)

    def test_score_does_not_change_before_game_starts(self) -> None:
        session = GameSession()
        session.register_catch()
        self.assertEqual(session.score, 0)

    def test_difficulty_selection_changes_lives_and_difficulty(self) -> None:
        easy = GameSession(Difficulty.EASY)
        easy.start()
        self.assertEqual(easy.lives, 5)

        hard = GameSession(Difficulty.HARD)
        hard.start()
        self.assertEqual(hard.lives, 2)
        self.assertGreater(hard.falling_speed, easy.falling_speed)

    def test_start_can_change_difficulty(self) -> None:
        session = GameSession(Difficulty.NORMAL)
        session.start(Difficulty.HARD)
        self.assertIs(session.difficulty, Difficulty.HARD)
        self.assertEqual(session.lives, 2)


if __name__ == "__main__":
    unittest.main()
