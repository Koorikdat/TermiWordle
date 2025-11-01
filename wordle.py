import os
import random

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
guess = ""


RED = "\033[31m"
YELLOW = "\033[33m"
GREEN = "\033[32m"
GREY = "\033[90m"
RESET = "\033[0m"

# Read words into an array
with open("words.txt") as f:
    word_array = [line.strip().upper() for line in f if line.strip()]


def generateSolution():
    possibles = word_array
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


def displayAlphabet(used_letters):
    """Display alphabet with used letters in grey"""
    output = ""
    for letter in alphabet:
        if letter in used_letters:
            output += f"{GREY}{letter}{RESET} "
        else:
            output += f"{letter} "
    return output


def gameLoop():
    play_again = True
    
    while play_again:
        os.system('cls' if os.name == 'nt' else 'clear')

        solution = generateSolution()
        turns = 0
        used_letters = set()  # Track used letters
        previous_guesses = []  # Track all previous guesses

        print("Welcome to Wordle! Terminal Edition, you have 5 attempts to guess the word.")
        print()

        print(f"{GREEN}This means the letter is in the correct position")
        print(f"{YELLOW}This means the letter is in the incorrect position")
        print(f"{RED}This means the letter is not in the word at all{RESET}")
        print()
        print(displayAlphabet(used_letters))
        print()
        
        game_ended = False

        while turns < 5:
            guess = input().upper()
            
            # Clear the input line
            print("\033[F\033[K", end='')
            
            if guess == "X": 
                print("Exiting the game. Goodbye!")
                game_ended = True
                play_again = False
                break
            
            if guess == solution:
                # Add letters to used set
                for letter in guess:
                    used_letters.add(letter)
                
                # Add to previous guesses
                previous_guesses.append(checkingLogic(guess, solution))
                
                # Redisplay everything
                os.system('cls' if os.name == 'nt' else 'clear')
                print("Welcome to Wordle! Terminal Edition, you have 5 attempts to guess the word.")
                print()
                print(f"{GREEN}This means the letter is in the correct position")
                print(f"{YELLOW}This means the letter is in the incorrect position")
                print(f"{RED}This means the letter is not in the word at all{RESET}")
                print()
                print(displayAlphabet(used_letters))
                print()
                for prev_guess in previous_guesses:
                    print(prev_guess)
                print()
                
                print(f"{GREEN}Congratulations! You've guessed the word correctly!{RESET} The word was: {GREEN}{solution}{RESET}")
                game_ended = True
                break

            if len(guess) != 5:
                print(f"{RED}Invalid input! Please enter a 5-letter word.{RESET}")
                continue

            # Add letters to used set
            for letter in guess:
                used_letters.add(letter)

            turns += 1
            
            # Add current guess to previous guesses
            previous_guesses.append(checkingLogic(guess, solution))
            
            # Clear screen and redisplay everything
            os.system('cls' if os.name == 'nt' else 'clear')
            print("Welcome to Wordle! Terminal Edition")
            print("You have 5 attempts to guess the word.")
            print("Press 'x' to end game at any time.")


            print()
            print(f"{GREEN}This means the letter is in the correct position")
            print(f"{YELLOW}This means the letter is in the incorrect position")
            print(f"{RED}This means the letter is not in the word at all{RESET}")
            print()
            print(displayAlphabet(used_letters))
            print()
            
            # Display all previous guesses
            for prev_guess in previous_guesses:
                print(prev_guess)

            if turns == 5 and guess != solution:
                print()
                print(f"{RED}Game Over! The word was: {solution}{RESET}")
                game_ended = True
                break
        
        # Simple continue prompt - no timer
        if game_ended and play_again:
            print()
            continue_input = input("Press 'a' to play again, or anything else to exit: ").strip().lower()
            
            if continue_input != 'a':
                print("Thanks for playing!")
                play_again = False


gameLoop()