from enum import Enum, auto


POINTS_PER_LEVEL = 5
STARTING_LIVES = 3
BASE_FALLING_SPEED = 210.0
FALLING_SPEED_PER_LEVEL = 35.0
BASE_SPAWN_INTERVAL = 1.15
SPAWN_INTERVAL_REDUCTION_PER_LEVEL = 0.1
MIN_SPAWN_INTERVAL = 0.35
MAX_STARS_PER_WAVE = 5


class GamePhase(Enum):
    START = auto()
    PLAYING = auto()
    GAME_OVER = auto()


class GameSession:
    """Track score, lives, game phase, and score-based difficulty."""

    def __init__(self) -> None:
        self.score = 0
        self.lives = STARTING_LIVES
        self.phase = GamePhase.START

    @property
    def level(self) -> int:
        return self.score // POINTS_PER_LEVEL + 1

    @property
    def falling_speed(self) -> float:
        return BASE_FALLING_SPEED + (self.level - 1) * FALLING_SPEED_PER_LEVEL

    @property
    def spawn_interval(self) -> float:
        interval = BASE_SPAWN_INTERVAL - (self.level - 1) * SPAWN_INTERVAL_REDUCTION_PER_LEVEL
        return max(MIN_SPAWN_INTERVAL, interval)

    @property
    def stars_per_wave(self) -> int:
        additional_stars = (self.level - 1) // 3
        return min(1 + additional_stars, MAX_STARS_PER_WAVE)

    def start(self) -> None:
        self.score = 0
        self.lives = STARTING_LIVES
        self.phase = GamePhase.PLAYING

    def register_catch(self) -> None:
        if self.phase is GamePhase.PLAYING:
            self.score += 1

    def register_miss(self) -> None:
        if self.phase is not GamePhase.PLAYING:
            return

        self.lives -= 1
        if self.lives == 0:
            self.phase = GamePhase.GAME_OVER
