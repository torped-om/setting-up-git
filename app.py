import random
try:
    num=random.randint(1,10)
    print(f"Your lucky number is {num}")
except Exception as e:
    print(f"An error occurred: {e}")