try:
    print(5/0)
except ZeroDivisionError:
    print("You can not divide by zero!")

print("No crash!")

print("\n")

print("Provide two numbers for a division sum: ")
print("Enter 'q' at any time to quit.")

while True:
    first_number = input("\n Please enter the first number: ")
    if first_number == 'q':
        break
    second_number = input("Please enter the second number: ")
    if second_number == 'q':
        break
    try:
        answer = int(first_number)/int(second_number)
    except ZeroDivisionError:
        print("Nice try, but you can't divide by zero.")
    else: 
        print(f"Your answer is {answer}.")