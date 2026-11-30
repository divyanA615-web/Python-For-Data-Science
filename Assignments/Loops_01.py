
'''
# Loops
Problem Statement:
You work in XYZ Corporation as a Data Analyst. Your company has told you to
work with the looping statements.
Tasks To Be Performed:
1. Print the numbers from 1 to 10 using while loop.
'''
# Task : Print Numbers 1 to 10 Using While Loop
def print_one_to_ten() -> None:
    counter: int = 1
    while counter <= 10:
        print(counter, end=" " if counter < 10 else "\n")
        counter += 1

print_one_to_ten()