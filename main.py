import random

from collections import Counter



DIFFICULTY = {"Easy" : 3, "Medium" : 5, "Hard" : 7}         # Dictionary mapping keys to number of digits to play with -- Functioning as enumerated list from lower level languages

class Answer_History:
    def __init__(self):
        self.logs = []                                      # Storing (a, b, c) data objects to represent guess
        self.reports = []                                   # Storing (a, b, c) data objects to represent guess result

    def add_log(self, input, result):
        self.logs.append(input)
        self.reports.append(result)

    def reset_log(self):
        self.logs.clear()
        self.reports.clear()

    def print_logs(self):                                       # Zip guesses and results and iterate through new list to print them as ordered attempts
        if len(self.logs) == 0:
            print("No attempts yet!")
            return
        
        hist_report = zip(self.logs, self.reports)

        quick_count = 1

        for a, b in hist_report:
            print(f"{quick_count}. {a} \nCorrect: {b[0]} -- Misplaced: {b[1]} -- Incorrect: {b[2]}")
            print()
            quick_count += 1



def select_difficulty():                                                                # Set return value by input
    while (True):
        raw_select = input("\nSelect a difficult: Easy (E) / Medium (M) / Hard (H), X to quit\n")
        evaluate = raw_select[0].capitalize()

        if evaluate == "E" or evaluate == "EASY":
            return 3

        elif evaluate == "M" or evaluate == "MED" or evaluate == "MEDIUM":
            return 5

        elif evaluate == "H" or evaluate == "HARD":
            return 7
        
        elif evaluate == "X":
            return "QUIT"


def generate_key(difficulty):
    key = [random.randint(0, 9) for __ in range(difficulty)]
    print(key)
    return key


def get_guess(difficulty):                                            # Take first three characters of input to operate, check for functional characters, return if so, fill cleaned guess if valid three digits found
    while (True):
        raw = input(f'\nGuess {difficulty} digits from 0-9! (X to quit, H for history): ')
        guess = []

        for char in raw:
            try:
                if char.capitalize() == "X":
                    return "X"
                
                
                elif char.capitalize() == "H":
                    return "H"
                
                int(char)

            except ValueError:
                break

            else:
                if int(char) > 9 or int(char) < 0:
                    break
                else:
                    guess.append(int(char))

        if len(guess) == difficulty:
            break

    return guess

def answer_check(guess, key, difficulty, answer_hist_obj):
    correct = sum(c == g for c, g in zip(guess, key))                   # Number correct is the sum of matching-element tuples from the zipped guess and key objects

    if correct == difficulty:
        return True

    guess_counts = Counter(guess)                       # Create counters (key : number of appearances in iterable) for guess and key
    key_counts = Counter(key)

    common = sum(min(guess_counts[i], key_counts[i]) for i in key_counts)   # Iterate through digits from the key within both counters, record the smaller multiplicity when present in both

    misplaced = common - correct                                # Difference of correct and common yields present but misplaced digits, to be passed for answer history
    incorrect = difficulty - correct - misplaced

    if correct > 0:
        print(f"You have {correct} {"digit" if correct == 1 else "digits"} correct! You're getting closer.")

        if misplaced > 0:
            print(f"You also have {misplaced} {"digit" if misplaced == 1 else "digits"} in the wrong {"place" if misplaced == 1 else "places"}.")
    
    elif misplaced > 0:
        print(f"You have {misplaced} {"digit" if misplaced == 1 else "digits"} in the wrong {"place" if misplaced == 1 else "places"}.")
    
    else:
        print("None of the digits are correct yet.")
    
    answer_hist_obj.add_log(guess, (correct, misplaced, incorrect))



def main():                                                         # Every time the user gets a prompt, they should be allowed to exit the program.
    print('You come across a locked safe... Try to crack it!')

    answer_hist = Answer_History()                                  # Instantiate answer history since it will always stay loaded, set the difficulty, make the first key, run the game loop
    difficulty = select_difficulty()
    if difficulty == "QUIT":
        return
    
    key = generate_key(difficulty)
    uncracked = True

    while uncracked:
        attempt = get_guess(difficulty)

        if attempt == "X":
            return
        
        elif attempt == "H":
            answer_hist.print_logs()

        elif answer_check(attempt, key, difficulty, answer_hist):
            cont_var = input("\nYou win! Continue? (Y/y) ")
            
            if cont_var.capitalize() == "Y":
                answer_hist.reset_log()
                difficulty = select_difficulty()
                continue

            else:
                uncracked = False
        else:
            continue

main()
