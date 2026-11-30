'''
# Conditional Statements
Problem Statement:
You work in XYZ Corporation as a Data Analyst. Your company has told you to
work with the if-else condition.
Tasks To Be Performed:
1. Take three user inputs and print the greatest number from those inputs
using if-else condition. Edge cases, if any, should also be handled.
'''
# Task : Greatest of Three User Inputs

def find_greatest_of_three(x: float, y: float, z: float) -> str:
    """
    Determines the maximum among three numbers, handling duplicate maxima.
    """
    if x >= y and x >= z:
        greatest = x
    elif y >= x and y >= z:
        greatest = y
    else:
        greatest = z

    # Edge case analysis for duplicates
    matches = [name for name, val in [('First', x), ('Second', y), ('Third', z)] if val == greatest]
    if len(matches) > 1:
        return f"The greatest value is {greatest} (tied between: {', '.join(matches)})"
    return f"The greatest value is {greatest}"

# Execution with sample inputs
try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    num3 = float(input("Enter third number: "))
    print(find_greatest_of_three(num1, num2, num3))
except ValueError:
    print("Invalid input. Please enter valid numerical values.")