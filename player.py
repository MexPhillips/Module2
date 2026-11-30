from dataclasses import dataclass, field

import arcade

from falling_star import FallingStar


BASKET_COLOR = (45, 205, 220)
BASKET_RIM_COLOR = (255, 205, 75)


@dataclass
class Player:
    window_width: int
    window_height: int
    width: float = 112
    height: float = 38
    speed: float = 430
    center_x: float = field(init=False)
    center_y: float = field(init=False)
    moving_left: bool = field(default=False, init=False)
    moving_right: bool = field(default=False, init=False)

    def __post_init__(self) -> None:
        self.center_x = self.window_width / 2
        self.center_y = self.height / 2 + 25

    @property
    def left(self) -> float:
        return self.center_x - self.width / 2

    @property
    def right(self) -> float:
        return self.center_x + self.width / 2

    @property
    def bottom(self) -> float:
        return self.center_y - self.height / 2

    @property
    def top(self) -> float:
        return self.center_y + self.height / 2

    def update(self, delta_time: float) -> None:
        direction = int(self.moving_right) - int(self.moving_left)
        self.center_x += direction * self.speed * delta_time

        half_width = self.width / 2
        self.center_x = max(half_width, min(self.center_x, self.window_width - half_width))

    def catches(self, star: FallingStar) -> bool:
        closest_x = max(self.left, min(star.center_x, self.right))
        closest_y = max(self.bottom, min(star.center_y, self.top))
        distance_x = star.center_x - closest_x
        distance_y = star.center_y - closest_y
        return distance_x**2 + distance_y**2 <= star.radius**2

    def draw(self) -> None:
        arcade.draw_lbwh_rectangle_filled(
            self.left,
            self.bottom,
            self.width,
            self.height,
            BASKET_COLOR,
        )
        arcade.draw_lbwh_rectangle_filled(
            self.left - 6,
            self.top - 5,
            self.width + 12,
            8,
            BASKET_RIM_COLOR,
        )
