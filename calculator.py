"""Simple calculator module supporting +, -, *, /."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def calculate(a: float, operator: str, b: float) -> float:
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    if operator not in operations:
        raise ValueError("Unsupported operator. Use one of: + - * /")

    return operations[operator](a, b)


if __name__ == "__main__":
    print("Simple Calculator")
    print("Supports: +  -  *  /")

    try:
        first = float(input("Enter first number: ").strip())
        op = input("Enter operator (+, -, *, /): ").strip()
        second = float(input("Enter second number: ").strip())

        result = calculate(first, op, second)
        print(f"Result: {result}")
    except ValueError as err:
        print(f"Error: {err}")
