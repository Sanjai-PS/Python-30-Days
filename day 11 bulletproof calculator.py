def get_numbers(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def operation():
    while True:
        op = input("Enter the operation you want to perform (+, -, *, /, %): ")
        if op in ['+', '-', '*', '/', '%']:
            return op
        else:
            print("Invalid operation. Please enter one of +, -, *, /, %.")

def calculate(num1, num2, op):
        if op == '+':
            return num1 + num2
        elif op == '-':
            return num1 - num2
        elif op == '*':
            return num1 * num2
        elif op == '/':
            if num2 != 0:
                return num1 / num2
            else:
                print("Error: Division by zero is not allowed.")
                return None
        elif op == '%':
            if num2 != 0:
                return num1 % num2
            else:
                print("Error: Modulo by zero is not allowed.")
                return None

def main():
    while True:
        num1 = get_numbers("Enter the first number: ")
        num2 = get_numbers("Enter the second number: ") 
        op = operation()
        result = calculate(num1, num2, op)
        if result is not None:
            print(f"The result of {num1} {op} {num2} is: {result}")
        again = input("Do you want to perform another calculation? (Y/N): ")
        if again.upper() != "Y":
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()

