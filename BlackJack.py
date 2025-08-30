import random

# Blackjack game
print("------------Welcome to the famous 21 card game------------")
player_name = input("What is your name: ")
print(f"Hello {player_name}, lets play the black jack game!")

user_count = 0
comp_count = 0
def pick_a_card():
    min_value = 1
    max_value = 11
    pick_a_card = random.randint(min_value, max_value)
    return pick_a_card

def computer_pick():
    min_value = 1
    max_value = 11
    computer_pick = random.randint(min_value, max_value)
    return computer_pick

keep_playing = "Y"
while keep_playing.upper() == "Y":
    card = pick_a_card()
    comp_card = computer_pick()
    user_count += card
    if comp_count < 19:
        comp_count += comp_card

    print(f"You picked {card}. Your total is now {user_count}.")
    print(f"The computer picked {comp_card}. The total is now {comp_count}.")

    if user_count > 21:
        print(f"💥 Bust! Your score is {user_count}. You lose.")
        break
    elif comp_count > 21:
        print(f"🎉 The computer busted with {comp_count}. You win!")
        break
    elif user_count == 21:
        print("🃏 BLACKJACK! You hit 21! You win!")
        break
    elif user_count < 21 and user_count > comp_count and comp_count >= 19:
        print(f"🏆 You win! Your score is {user_count}, and the computer stopped at {comp_count}.")
        break
    elif user_count == comp_count and user_count <= 21:
        print("🤝 It's a tie!")
        break
    else:
        print(f"🤔 Game continues... Your score: {user_count}, Computer score: {comp_count}")
        keep_playing = input("Do you want to pick another card? [Y/N]: ")

keep_playing = "N"
print("Thank you for playing")