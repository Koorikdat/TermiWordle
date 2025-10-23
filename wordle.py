import os
import random




guess = ""


RED = "\033[31m"
YELLOW = "\033[33m"
GREEN = "\033[32m"
RESET = "\033[0m"


def generateSolution():
     
     possibles = ["CRANE", "SLATE", "PLANT", "BRICK", "GHOST", "FLAME", "SHORE", "TRUCK", "BLINK", "CROWN", "GLASS", "PLATE", "BRAVE", "SHEEP", "GRIND", "FRAME", "STONE", "TRACK", "BLAST", "CLOTH"]
     word = possibles[(random.randrange(1,len(possibles)))]
     return word
     



def checkingLogic(guess, solution):
    output = ""

    # check if letter is in correct place
    for i in range(len(guess)):
          if guess[i] == solution[i]:
                output += f"{GREEN}{guess[i]}{RESET}"  # Green for correct place
          elif guess[i] in solution:
                output += f"{YELLOW}{guess[i]}{RESET}"  # Yellow for wrong place
          else:
                output += f"{RED}{guess[i]}{RESET}"  # Red for not in word
    return output



def gameLoop():

    os.system('cls' if os.name == 'nt' else 'clear')

    solution = generateSolution()
    turns = 0

    print("Welcome to Wordle! Terminal Edition, you have 5 attempts to guess the word.")
    print()

    print(f"{GREEN}This means the letter is in the correct position")
    print(f"{YELLOW}This means the letter is in the incorrect position")
    print(f"{RED}This means the letter is not in the word at all{RESET}")
    print()

    while turns < 5:
        guess = input().upper()
        
        # Clear the input line
        print("\033[F\033[K", end='')

        if guess == "X": 
            print("Exiting the game. Goodbye!")
            break
        
        if guess == solution:
            print(f"{GREEN}Congratulations! You've guessed the word correctly!{RESET} The word was: {GREEN}{solution}")
            break

        if len(guess) != 5:
            print(f"{RED}Invalid input! Please enter a 5-letter word.{RESET}")
            continue

        turns += 1
        print(checkingLogic(guess, solution))

    if turns == 5 and guess != solution:
        print(f"{RED}Game Over! The word was: {solution}{RESET}")



gameLoop()
