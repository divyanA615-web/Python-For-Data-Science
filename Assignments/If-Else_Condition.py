###  If-Else Condition 
'''
Problem Statement:
You work in XYZ Corporation as a Data Analyst. Your company has told you to
work with the if-else condition.
Tasks To Be Performed:
    1. Input the values of a and b as 10 and 20 respectively.
     Now check if a is greater or b is greater using if condition.
     Think about all the edge cases,and print the statements accordingly.
'''
# Task : Compare a=10 and b=20 with Edge Cases


import math

a = 10
b = float("nan")

def is_valid_number(val): # type: ignore
    return isinstance(val, (int, float)) and not isinstance(val, bool) and not math.isnan(val)

if not (is_valid_number(a) and is_valid_number(b)):
    print(f"Invalid comparison: cannot reliably compare a={a!r} and b={b!r}")
elif a > b:
    print(f"a ({a}) is greater than b ({b})")
elif b > a:
    print(f"b ({b}) is greater than a ({a})")
else:
    print(f"a ({a}) and b ({b}) are equal")