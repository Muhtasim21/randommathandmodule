import random

options=["rock", "paper", "scissors"]

user_choice = input("choose rock, paper, scissors: ").lower()

computer_choice = random.choice(options)

print("You chose:", user_choice)
print("computer chose:", computer_choice)

if user_choice == computer_choice:
    print("Its a tie!")

elif user_choice == "rock" and computer_choice == "scissors":
    print("You win!")

elif user_choice == "paper" and computer_choice == "rock":
    print("You win!")

elif user_choice == "scissors" and computer_choice == "paper":
    print("You win!")

else:
    print("you loose!")





import math

print(math.sin(45))
print(math.cos(45))
print(math.tan(45))

print(math.ceil(45.490))
print(math.floor(45.890))
print(math.factorial(5))

