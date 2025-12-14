import random

List = ["Masud Ali", "Arju Pervin"]

i = 0
num = random.randint(1, 10)  # generate random number once

while True:
    choice = int(input(f"Enter a number {List[i]} between 1 to 10: "))
    
    if choice == num:
        print(f"{List[i]} won!")
        break
    else:
        print("Wrong guess! Try again.\n")
        i = 1 - i   # switch between 0 and 1
