def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

def calculator():
    should_accumulate = True
    num1 = float(input("What is the first number?: "))

    while should_accumulate:
        for symbol in operations:
            print(symbol)
        operation_symbol = input("Pick an operation: ").strip() 
        num2 = float(input("What is the next number?: "))
        if operation_symbol in operations:
            answer = operations[operation_symbol](num1, num2)
            print(f"{num1} {operation_symbol} {num2} = {answer}")
        else:
            print("Invalid operation symbol entered. Please try again.")
            
            continue 

        choice = input(f"Type 'y' to continue calculating with {answer}, or type 'n' to start a new calculation: ").strip().lower()

        if choice == "y":
            num1 = answer
        else:
            should_accumulate = False
            print("\n" * 5)
            
            calculator()
            
calculator()
