import random
from typing import Optional

from .ball import Ball
from .paddle import Paddle


class Game:
    """Core Pong game state and logic, independent of any rendering."""

    WIN_SCORE = 7
    # Paddle x positions relative to left/right edges
    LEFT_PADDLE_X = 1
    RIGHT_PADDLE_OFFSET = 2  # from right edge

    def __init__(self, width: int = 80, height: int = 24) -> None:
        self.width = width
        self.height = height
        self.left_score = 0
        self.right_score = 0
        self.game_over = False
        self.winner: Optional[str] = None
        self._rng = random.Random()
        self._reset_objects()

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def update(self) -> None:
        """Advance the game state by one tick."""
        if self.game_over:
            return

        self.ball.move()
        self._handle_wall_collision()
        # Scoring must be resolved before paddle collision so that a ball
        # travelling past the boundary is not incorrectly bounced back.
        if self._handle_scoring():
            return
        self._handle_paddle_collision()

    def move_left_paddle_up(self) -> None:
        self.left_paddle.move_up(min_y=1)

    def move_left_paddle_down(self) -> None:
        self.left_paddle.move_down(max_y=self.height - 1)

    def move_right_paddle_up(self) -> None:
        self.right_paddle.move_up(min_y=1)

    def move_right_paddle_down(self) -> None:
        self.right_paddle.move_down(max_y=self.height - 1)

    def reset(self) -> None:
        """Restart the game from scratch."""
        self.left_score = 0
        self.right_score = 0
        self.game_over = False
        self.winner = None
        self._reset_objects()

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _reset_objects(self) -> None:
        cx = self.width // 2
        cy = self.height // 2
        dx = self._rng.choice([-1.0, 1.0])
        dy = self._rng.choice([-1.0, 1.0])
        self.ball = Ball(cx, cy, dx, dy)
        paddle_y = cy - Paddle.DEFAULT_HEIGHT // 2
        self.left_paddle = Paddle(self.LEFT_PADDLE_X, paddle_y)
        self.right_paddle = Paddle(self.width - self.RIGHT_PADDLE_OFFSET, paddle_y)

    def _handle_wall_collision(self) -> None:
        # Top wall (row 1 is the play area ceiling, row 0 is the border)
        if self.ball.y <= 1:
            self.ball.y = 1.0
            if self.ball.dy < 0:
                self.ball.bounce_vertical()
        # Bottom wall
        elif self.ball.y >= self.height - 2:
            self.ball.y = float(self.height - 2)
            if self.ball.dy > 0:
                self.ball.bounce_vertical()

    def _handle_paddle_collision(self) -> None:
        bx = int(self.ball.x)
        by = int(self.ball.y)

        # Left paddle: ball moving left, reaching paddle x
        if (
            self.ball.dx < 0
            and bx <= self.left_paddle.x
            and self.left_paddle.y <= by <= self.left_paddle.bottom
        ):
            self.ball.bounce_horizontal()
            self.ball.x = float(self.left_paddle.x + 1)

        # Right paddle: ball moving right, reaching paddle x
        elif (
            self.ball.dx > 0
            and bx >= self.right_paddle.x
            and self.right_paddle.y <= by <= self.right_paddle.bottom
        ):
            self.ball.bounce_horizontal()
            self.ball.x = float(self.right_paddle.x - 1)

    def _handle_scoring(self) -> bool:
        """Return True if a point was scored (and ball was reset)."""
        if self.ball.x < 0:
            self.right_score += 1
            self._check_win()
            if not self.game_over:
                self._reset_ball_centre()
            return True
        elif self.ball.x >= self.width:
            self.left_score += 1
            self._check_win()
            if not self.game_over:
                self._reset_ball_centre()
            return True
        return False

    def _reset_ball_centre(self) -> None:
        cx = self.width // 2
        cy = self.height // 2
        dx = self._rng.choice([-1.0, 1.0])
        dy = self._rng.choice([-1.0, 1.0])
        self.ball = Ball(cx, cy, dx, dy)

    def _check_win(self) -> None:
        if self.left_score >= self.WIN_SCORE:
            self.game_over = True
            self.winner = "Player 1"
        elif self.right_score >= self.WIN_SCORE:
            self.game_over = True
            self.winner = "Player 2"
