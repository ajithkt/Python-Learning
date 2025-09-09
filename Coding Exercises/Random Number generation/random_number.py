import random

try:
    lower_bound = int(input("Enter the lower bound: "))
    upper_bound = int(input("Enter the Upper bound: "))
    random_number = random.randint(lower_bound,upper_bound+1)
    print(random_number)
except ValueError:
    print("The input provided are not proper." )