class Paddle:
    """Represents a player paddle."""

    DEFAULT_HEIGHT = 4

    def __init__(self, x: int, y: int, height: int = DEFAULT_HEIGHT) -> None:
        self.x = x
        self.y = y
        self.height = height

    def move_up(self, min_y: int = 0) -> None:
        """Move paddle up, clamped to min_y."""
        if self.y > min_y:
            self.y -= 1

    def move_down(self, max_y: int) -> None:
        """Move paddle down, clamped so bottom edge stays below max_y."""
        if self.bottom < max_y:
            self.y += 1

    @property
    def bottom(self) -> int:
        return self.y + self.height - 1
