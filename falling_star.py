import math
import random
from dataclasses import dataclass

import arcade


STAR_COLOR = (255, 220, 95)
INNER_RADIUS_RATIO = 0.43
STAR_POINT_COUNT = 10
DEFAULT_STAR_RADIUS = 15


@dataclass
class FallingStar:
    center_x: float
    center_y: float
    speed: float
    radius: float = 15

    @property
    def is_off_screen(self) -> bool:
        return self.center_y + self.radius < 0

    def update(self, delta_time: float) -> None:
        self.center_y -= self.speed * delta_time

    def draw(self) -> None:
        points = []
        for index in range(STAR_POINT_COUNT):
            angle = math.radians(90 + index * 360 / STAR_POINT_COUNT)
            radius = self.radius if index % 2 == 0 else self.radius * INNER_RADIUS_RATIO
            x = self.center_x + math.cos(angle) * radius
            y = self.center_y + math.sin(angle) * radius
            points.append((x, y))

        arcade.draw_polygon_filled(points, STAR_COLOR)


def create_star_wave(
    count: int,
    speed: float,
    window_width: int,
    spawn_y: float,
    generator: random.Random,
    radius: float = DEFAULT_STAR_RADIUS,
) -> list[FallingStar]:
    return [
        FallingStar(
            center_x=generator.uniform(radius, window_width - radius),
            center_y=spawn_y,
            speed=speed,
            radius=radius,
        )
        for _ in range(count)
    ]
