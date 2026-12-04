from rich.console import Console

BEATS: dict[str, set[str]] = {
    "rock": {"scissors"},
    "paper": {"rock"},
    "scissors": {"paper"},
}


def evaluate_round(player_one: str, player_two: str) -> str:
    move_one = player_one.strip().lower()
    move_two = player_two.strip().lower()

    if move_one not in BEATS or move_two not in BEATS:
        raise ValueError(f"Invalid move. Allowed moves: {', '.join(BEATS.keys())}")

    if move_one == move_two:
        return "draw"

    if move_two in BEATS[move_one]:
        return "player_one"

    return "player_two"


def display_result(player_one: str, player_two: str) -> None:
    console = Console()
    try:
        winner = evaluate_round(player_one, player_two)
        console.print(f"{player_one} vs {player_two} -> the winner is {winner}")
    except ValueError as err:
        console.print(f"[bold red]Error:[/] {err}")


if __name__ == "__main__":
    move_p1 = input("Player one: ")
    move_p2 = input("Player two: ")
    display_result(move_p1, move_p2)