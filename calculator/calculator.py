while True:
    print("\n--- Simple Calculator ---")

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("Operations: +  -  *  /")
    op = input("Choose operation (or type 'exit' to quit): ")

    if op == "exit":
        print("Calculator band ho gaya ")
        break

    if op == "+":
        print("Result:", num1 + num2)

    elif op == "-":
        print("Result:", num1 - num2)

    elif op == "*":
        print("Result:", num1 * num2)

    elif op == "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print(" Cannot divide by zero")

    else:
        print(" Invalid operation")