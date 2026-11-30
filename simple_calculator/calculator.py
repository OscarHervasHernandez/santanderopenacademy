def calculator():
    """Run an interactive calculator until the user types exit.

    Repeatedly asks for an operation (addition, sustraction,
    multiplication, or division) and two numbers, then prints the
    result. Rejects division by zero and unknown operations. Stops
    when the operation is "exit".
    """
    # 1. Ask the user for an operation
    # (addition,sustraction,multiplication,division) and two numbers (integers or floats) [x]
    # 4. It must be repeated until the user types "exit" as an operation

    while True:
        operation = input("Enter an operation (addition,sustraction,multiplication,division) or exit: ")

        if operation == "exit":
            print("Exiting the program...")
            break

        number1 = float(input("Enter the first number: "))
        number2 = float(input("Enter the second number: "))

        # 2. Execute the operation
        # 3. Print the result
        if operation == "addition":
            result = number1 + number2
            print(f"The result is {result}")
        elif operation == "sustraction":
            result = number1 - number2
            print(f"The result is {result}")
        elif operation == "multiplication":
            result = number1 * number2
            print(f"The result is {result}")
        elif operation == "division":
            if number2 == 0:
                print("Error: Division by zero")
            else:
                result = number1 / number2
                print(f"The result is {result}")
        else:
            print("Invalid operation, try again")


if __name__ == "__main__":
    calculator()
