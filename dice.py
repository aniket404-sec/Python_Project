import random

def roll_dice():
    return random.randint(1, 6)

def play_round(round_number):
    print(f"\nRound {round_number}")
    input("Press Enter to roll your dice...")
    player_roll = roll_dice()
    computer_roll = roll_dice()
    print(f"You rolled: {player_roll}")
    print(f"Computer rolled: {computer_roll}")
    if player_roll > computer_roll:
        print("You win this round!")
        return 1, 0
    elif computer_roll > player_roll:
        print("Computer wins this round!")
        return 0, 1
    else:
        print("It's a tie this round!")
        return 0, 0

def play_game():
    player_score = 0
    computer_score = 0
    rounds = 5
    print("Welcome to the Dice Game!")
    print("You will play against the computer for 5 rounds.")
    for i in range(1, rounds + 1):
        p, c = play_round(i)
        player_score += p
        computer_score += c
        print(f"Current Score -> You: {player_score}, Computer: {computer_score}")
    print("\nFinal Results:")
    print(f"You: {player_score}, Computer: {computer_score}")
    if player_score > computer_score:
        print("Congratulations, you win the game!")
    elif computer_score > player_score:
        print("Computer wins the game!")
    else:
        print("The game ends in a tie!")

def main():
    while True:
        play_game()
        choice = input("\nDo you want to play again? (y/n): ").lower()
        if choice != 'y':
            print("Thanks for playing! Goodbye.")
            break

if __name__ == "__main__":
    main()
