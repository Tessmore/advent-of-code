import sys
from collections import defaultdict
from dataclasses import dataclass

@dataclass(frozen=True)
class Point:
    x: int
    y: int

@dataclass(frozen=True)
class RotatedSquare:
    """A tilted square: `top` is the highest corner, (dx, dy) is the step from `top` to `right`."""
    top: Point
    dx: int
    dy: int

    @property
    def right(self) -> Point:
        return Point(self.top.x + self.dx, self.top.y + self.dy)

    @property
    def left(self) -> Point:
        # the same step turned a quarter: (dx, dy) -> (-dy, dx)
        return Point(self.top.x - self.dy, self.top.y + self.dx)

    @property
    def bottom(self) -> Point:
        return Point(self.top.x + self.dx - self.dy, self.top.y + self.dy + self.dx)

    @property
    def corners(self) -> tuple[Point, Point, Point, Point]:
        return (self.top, self.right, self.left, self.bottom)


class Grid:
    def __init__(self, text: str):
        self.points: set[Point] = set()
        self.rows: dict[int, list[Point]] = defaultdict(list)  # y -> points on that line, left to right

        for y, line in enumerate(text.strip().splitlines()):
            for x, char in enumerate(line):
                if char == "#":
                    point = Point(x, y)
                    self.points.add(point)
                    self.rows[y].append(point)

    def rotated_squares(self) -> list[RotatedSquare]:
        result = []

        for top in self.points:
            for right in self.points:
                dx = right.x - top.x
                dy = right.y - top.y

                if dx <= 0 or dy < 0:
                    continue

                candidate = RotatedSquare(top, dx, dy)

                if candidate.left in self.points and candidate.bottom in self.points:
                    result.append(candidate)

        return result


text = sys.stdin.read().removeprefix("﻿")

# Part 2: Find total number of rotated squares
g = Grid(text)
print(len(g.rotated_squares()))
