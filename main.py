import random

def roll_die():
    return random.randint(1, 6)

print("🎲 Welcome to the Dice Rolling Game!")

while True:
    input("\nPress Enter to roll your die...")

    player_roll = roll_die()
    print(f"You rolled: {player_roll}")

    computer_roll = roll_die()
    print(f"Computer rolled: {computer_roll}")

    if player_roll > computer_roll:
        print("🎉 You win!")
        break
    elif player_roll < computer_roll:
        print("😢 Computer wins!")
        break
    else:
        print("🤝 It's a tie! Roll again...")
