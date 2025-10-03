import random

"""
1 for Snake
-1 for Water
0 for Gun
"""

computer = random.choice([1, -1, 0])

# User input
youstr = input("Enter your choice (s for Snake, w for Water, g for Gun): ").lower()

# Valid choices dictionary
youDict = {"s": 1, "w": -1, "g": 0}

# Check for invalid input
if youstr not in youDict:
    print("Invalid input! Please enter 's', 'w', or 'g'.")
else:
    you = youDict[youstr]

    print("Computer chose:", {1: "Snake", -1: "Water", 0: "Gun"}[computer])
    print("You chose:", {1: "Snake", -1: "Water", 0: "Gun"}[you])

    # Game logic
    if computer == you:
        print("It's a draw!")
    elif (computer == -1 and you == 1) or (computer == 1 and you == 0) or (computer == 0 and you == -1):
        print("You win!")
    else:
        print("You lose!")
