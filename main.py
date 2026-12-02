# minutes to hours:
def ask_time(prompt):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Not a number, try again")
            continue
        if value < 0:
            print("Number must be 0 or more")
            continue
        return value


def calc_time(total):
    return total // 60, total % 60


minutes = ask_time("How many minutes? :")


h, m = calc_time(minutes)

print(f"{minutes} minutes is {h} hours and {m} minutes")

# Simple calculator:


def ask_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Not a number, try again")


def calc(first, second):
    print(f"{first} + {second} = {first + second}")
    print(f"{first} - {second} = {first - second}")
    print(f"{first} * {second} = {first * second}")
    print(f"{first} ** {second} = {first**second}")
    try:
        print(f"{first} / {second} = {first / second}")
        print(f"{first} // {second} = {first // second}")
        print(f"{first} % {second} = {first % second}")
    except ZeroDivisionError:
        print("Can't divide by zero")


first_num = ask_number("First number is: ")
second_num = ask_number("Second number is: ")

calc(first_num, second_num)
