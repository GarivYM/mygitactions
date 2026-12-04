import pytest
from app.main import evaluate_round


def test_player_one_wins():
    assert evaluate_round("rock", "scissors") == "player_one"
    assert evaluate_round("paper", "rock") == "player_one"
    assert evaluate_round("scissors", "paper") == "player_one"


def test_player_two_wins():
    assert evaluate_round("scissors", "rock") == "player_two"
    assert evaluate_round("rock", "paper") == "player_two"
    assert evaluate_round("paper", "scissors") == "player_two"


def test_draw_and_case_insensitivity():
    assert evaluate_round("Rock", "  ROCK ") == "draw"


def test_invalid_move_raises_value_error():
    with pytest.raises(ValueError):
        evaluate_round("lizard", "rock")

    with pytest.raises(ValueError):
        evaluate_round("rock", "")