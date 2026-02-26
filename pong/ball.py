class Ball:
    """Represents the Pong ball with position and velocity."""

    def __init__(self, x: float, y: float, dx: float = 1.0, dy: float = 1.0) -> None:
        self.x = float(x)
        self.y = float(y)
        self.dx = float(dx)
        self.dy = float(dy)

    def move(self) -> None:
        """Advance the ball one step in its current direction."""
        self.x += self.dx
        self.y += self.dy

    def bounce_vertical(self) -> None:
        """Reverse vertical velocity (top/bottom wall hit)."""
        self.dy = -self.dy

    def bounce_horizontal(self) -> None:
        """Reverse horizontal velocity (paddle hit)."""
        self.dx = -self.dx
