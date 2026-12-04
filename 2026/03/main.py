import sys
from collections import defaultdict
from dataclasses import dataclass

@dataclass(frozen=True)
class Point:
    x: int
    y: int


@dataclass(frozen=True)
class Square:
    top_left: Point
    size: int

    @property
    def top_right(self) -> Point:
        return Point(self.top_left.x + self.size, self.top_left.y)

    @property
    def bottom_left(self) -> Point:
        return Point(self.top_left.x, self.top_left.y + self.size)

    @property
    def bottom_right(self) -> Point:
        return Point(self.top_left.x + self.size, self.top_left.y + self.size)

    @property
    def corners(self) -> tuple[Point, Point, Point, Point]:
        return (self.top_left, self.top_right, self.bottom_left, self.bottom_right)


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

    def squares(self) -> list[Square]:
        result = []

        for top_left in self.points:
            for top_right in self.rows[top_left.y]:
                size = top_right.x - top_left.x
                if size <= 0:
                    continue  # only look to the right, and skip the point itself

                candidate = Square(top_left, size)

                if candidate.bottom_left in self.points and candidate.bottom_right in self.points:
                    result.append(candidate)
        return result

text = sys.stdin.read()

# Part 1: Find total number of squares
g = Grid(text)
print(len(g.squares()))
