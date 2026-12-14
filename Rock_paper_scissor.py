"""Command-line Rock, Paper, Scissors game with score tracking."""
import random

EMOJIS = {"r": "🪨", "p": "📜", "s": "✂️"}
BEATS = {"r": "s", "p": "r", "s": "p"}  # key beats value


def get_user_choice():
    """Ask until the user enters a valid choice."""
    while True:
        choice = input("Rock, paper, or scissors? (r/p/s): ").strip().lower()
        if choice in BEATS:
            return choice
        print("Invalid choice!")


def get_computer_choice():
    """Pick a random choice for the computer."""
    return random.choice(list(BEATS))


def determine_winner(user, computer):
    """Return 'win', 'lose' or 'tie' from the user's point of view."""
    if user == computer:
        return "tie"
    return "win" if BEATS[user] == computer else "lose"


def show_choices(user, computer):
    print(f"You chose {EMOJIS[user]}")
    print(f"Computer chose {EMOJIS[computer]}")


def play_round():
    """Play one round and return its result."""
    user = get_user_choice()
    computer = get_computer_choice()
    show_choices(user, computer)
    result = determine_winner(user, computer)
    print({"win": "You win!", "lose": "You lose!", "tie": "Tie!"}[result])
    return result


def play_game():
    """Play rounds until the user quits, then return the scores."""
    scores = {"win": 0, "lose": 0, "tie": 0}
    while True:
        scores[play_round()] += 1
        if input("Continue? (y/n): ").strip().lower() == "n":
            break
    print(f"Wins: {scores['win']} | Losses: {scores['lose']} | Ties: {scores['tie']}")
    return scores


if __name__ == "__main__":
    play_game()