'''
# Loops
Problem Statement:
You work in XYZ Corporation as a Data Analyst. Your company has told you to
work with the looping statements.
Tasks To Be Performed:
1. Create a list that has 10, 23, 4, 26, 4, 75, 24, 54 values and with the help
of while loop fetch the even numbers and print the numbers.
'''
# Task : Fetch Even Numbers using While Loop
from typing import List

def extract_evens_while(data: List[int]) -> List[int]:
    evens: List[int] = []
    index: int = 0
    while index < len(data):
        if data[index] % 2 == 0:
            evens.append(data[index])
        index += 1
    return evens

values = [10, 23, 4, 26, 4, 75, 24, 54]
even_numbers = extract_evens_while(values)
print("Even numbers extracted:", even_numbers)