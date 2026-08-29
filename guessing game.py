import random
lowest_no = 1
highest_no = 100
answer = random.randint(lowest_no, highest_no)
print(answer)
guesses = 0
is_Running = True
print("*****Python Number Guessing Game*****")
print(f"Select a number between {lowest_no} and {highest_no}")
while is_Running:
    guess = input("Enter your Guess: ")
    if guess.isdigit():
        guess = int(guess)
        guess += 1
        if guess < lowest_no or guess > highest_no:
            print("That number is out of range")
            print(f"(*PLEASE*)Select a number between {lowest_no} and {highest_no}")
        elif guess < answer:
            print("Too Low Try again ")
        elif guess > answer:
            print("Too High")
        else:
            print(f"CORRECT! The answer is {answer}")
            print(f"Number of guesses {guesses}")
            is_Running = False

    else:
        print("Invalid Guess")
        print(f"(*PLEASE*)Select a number between {lowest_no} and {highest_no}")

