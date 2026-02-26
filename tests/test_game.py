import pytest
from pong.ball import Ball
from pong.game import Game


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def make_game(width: int = 80, height: int = 24) -> Game:
    """Return a fresh game with a deterministic RNG seed."""
    game = Game(width=width, height=height)
    game._rng.seed(0)
    return game


# ---------------------------------------------------------------------------
# Initial state
# ---------------------------------------------------------------------------


def test_initial_scores_are_zero():
    game = make_game()
    assert game.left_score == 0
    assert game.right_score == 0


def test_initial_game_not_over():
    game = make_game()
    assert not game.game_over
    assert game.winner is None


def test_initial_ball_at_centre():
    game = make_game()
    assert int(game.ball.x) == 40
    assert int(game.ball.y) == 12


# ---------------------------------------------------------------------------
# Ball boundary collisions
# ---------------------------------------------------------------------------


def test_ball_bounces_off_top_wall():
    game = make_game()
    game.ball = Ball(40, 1, 0, -1)
    game.update()
    assert game.ball.dy > 0  # direction reversed


def test_ball_bounces_off_bottom_wall():
    game = make_game()
    game.ball = Ball(40, game.height - 2, 0, 1)
    game.update()
    assert game.ball.dy < 0  # direction reversed


def test_ball_does_not_bounce_mid_field():
    game = make_game()
    game.ball = Ball(40, 12, 1, 1)
    original_dy = game.ball.dy
    game.update()
    assert game.ball.dy == original_dy


# ---------------------------------------------------------------------------
# Paddle collisions
# ---------------------------------------------------------------------------


def test_ball_bounces_off_left_paddle():
    game = make_game()
    lp = game.left_paddle
    # Place ball exactly at paddle x, within paddle y range, moving left
    game.ball = Ball(lp.x, lp.y + 1, -1, 0)
    game.update()
    assert game.ball.dx > 0  # reversed to positive (moving right)


def test_ball_bounces_off_right_paddle():
    game = make_game()
    rp = game.right_paddle
    # Place ball at paddle x, within y range, moving right
    game.ball = Ball(rp.x, rp.y + 1, 1, 0)
    game.update()
    assert game.ball.dx < 0  # reversed to negative (moving left)


def test_ball_misses_left_paddle_scores_right():
    game = make_game()
    lp = game.left_paddle
    # Ball at x=0 (one step from the left boundary), y outside paddle range.
    # After move it will be at x=-1 (<0) → right scores without hitting the paddle.
    game.ball = Ball(0, lp.bottom + 5, -1, 0)
    game.update()
    assert game.right_score == 1
    assert game.left_score == 0


def test_ball_misses_right_paddle_scores_left():
    game = make_game()
    rp = game.right_paddle
    # Ball at x=width-1, y outside paddle range.
    # After move it will be at x=width (>=width) → left scores without hitting the paddle.
    game.ball = Ball(game.width - 1, rp.bottom + 5, 1, 0)
    game.update()
    assert game.left_score == 1
    assert game.right_score == 0


# ---------------------------------------------------------------------------
# Scoring
# ---------------------------------------------------------------------------


def test_right_scores_when_ball_exits_left():
    game = make_game()
    game.ball = Ball(-1, 12, -1, 0)
    game.update()
    assert game.right_score == 1


def test_left_scores_when_ball_exits_right():
    game = make_game()
    game.ball = Ball(game.width, 12, 1, 0)
    game.update()
    assert game.left_score == 1


def test_ball_resets_after_score():
    game = make_game()
    game.ball = Ball(-1, 12, -1, 0)
    game.update()
    # Ball should be near centre after reset
    assert abs(game.ball.x - game.width // 2) <= 1
    assert abs(game.ball.y - game.height // 2) <= 1


# ---------------------------------------------------------------------------
# Win condition
# ---------------------------------------------------------------------------


def test_left_player_wins_at_win_score():
    game = make_game()
    game.left_score = Game.WIN_SCORE - 1
    game.ball = Ball(game.width, 12, 1, 0)
    game.update()
    assert game.game_over
    assert game.winner == "Player 1"


def test_right_player_wins_at_win_score():
    game = make_game()
    game.right_score = Game.WIN_SCORE - 1
    game.ball = Ball(-1, 12, -1, 0)
    game.update()
    assert game.game_over
    assert game.winner == "Player 2"


def test_game_stops_updating_after_win():
    game = make_game()
    game.game_over = True
    game.winner = "Player 1"
    game.left_score = Game.WIN_SCORE
    original_x = game.ball.x
    game.update()
    assert game.ball.x == original_x  # no movement


# ---------------------------------------------------------------------------
# Paddle movement
# ---------------------------------------------------------------------------


def test_move_left_paddle_up():
    game = make_game()
    initial_y = game.left_paddle.y
    game.move_left_paddle_up()
    assert game.left_paddle.y == initial_y - 1


def test_move_left_paddle_down():
    game = make_game()
    initial_y = game.left_paddle.y
    game.move_left_paddle_down()
    assert game.left_paddle.y == initial_y + 1


def test_move_right_paddle_up():
    game = make_game()
    initial_y = game.right_paddle.y
    game.move_right_paddle_up()
    assert game.right_paddle.y == initial_y - 1


def test_move_right_paddle_down():
    game = make_game()
    initial_y = game.right_paddle.y
    game.move_right_paddle_down()
    assert game.right_paddle.y == initial_y + 1


# ---------------------------------------------------------------------------
# Reset
# ---------------------------------------------------------------------------


def test_reset_clears_scores_and_game_over():
    game = make_game()
    game.left_score = 5
    game.right_score = 3
    game.game_over = True
    game.winner = "Player 1"
    game.reset()
    assert game.left_score == 0
    assert game.right_score == 0
    assert not game.game_over
    assert game.winner is None


def test_reset_repositions_ball_to_centre():
    game = make_game()
    game.ball = Ball(0, 0, -1, -1)
    game.reset()
    assert abs(game.ball.x - game.width // 2) <= 1
    assert abs(game.ball.y - game.height // 2) <= 1
