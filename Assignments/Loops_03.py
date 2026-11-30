'''
# Loops
Problem Statement:
You work in XYZ Corporation as a Data Analyst. Your company has told you to
work with the looping statements.
Tasks To Be Performed:
1. Create an array that has user defined inputs and with the help of for loop,
fetch all the prime numbers and print the numbers
 '''
# Task : Fetch Prime Numbers from User-Defined Array

import math
from typing import List

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

def get_primes_from_input() -> List[int]:
    raw_input = input("Enter numbers separated by spaces: ")
    numbers = [int(val) for val in raw_input.split()]
    primes: List[int] = []
    for num in numbers:
        if is_prime(num):
            primes.append(num)
    return primes

# Execution
try:
    result_primes = get_primes_from_input()
    print("Prime numbers found:", result_primes)
except ValueError:
    print("Please enter valid integers.")