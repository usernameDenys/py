# minutes to hours:

min = int(input("How much minutes? :"))


def calcTime(total):
    hours = min // 60
    minutes = min % 60
    return hours, minutes


h, m = calcTime(min)

print(f"In {min} minutes is {h} hours and {m} minutes")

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
        print("Cant divide by zero")


first_num = ask_number("First number is: ")
second_num = ask_number("Second number is: ")

calc(first_num, second_num)
