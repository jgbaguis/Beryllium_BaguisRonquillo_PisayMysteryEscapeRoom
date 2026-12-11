# STEP 14
from escape_puzzle import EscapePuzzle
from game_system import escape_puzzles
from game_system import view_progress
from game_system import solve_current_puzzle
from game_system import view_attempts

def main():
    while True:
        print("\n====================================")
        print("     PISAY MYSTERY ESCAPE ROOM")
        print("====================================")
        print("1. View Puzzle Progress")
        print("2. Solve Current Puzzle")
        print("3. View Incorrect Attempts")
        print("4. Exit Game")
        print("====================================")
        userInput = input("Enter your choice (1-4): " + "\n")

        if userInput == "1":
            view_progress()
        elif userInput == "2":
            solve_current_puzzle()
        elif userInput == "3":
            view_attempts()
        elif userInput == "4":
            print("Exiting the game. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.\n")

if __name__ == "__main__":
    main()