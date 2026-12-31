"""Basic calculator for commands like 'calculate 12 + 8'."""
import math

OPERATORS = "+-*/"


def parse_expression(text):
    """Split 'calculate 12+8' into (12.0, '+', 8.0). Raise ValueError if bad."""
    parts = text.split(maxsplit=1)
    if len(parts) < 2:
        raise ValueError("missing expression")
    expression = parts[1].replace(" ", "")
    # Start at position 1 so a leading minus sign stays with the number.
    for index in range(1, len(expression)):
        if expression[index] in OPERATORS:
            first = float(expression[:index])
            second = float(expression[index + 1:])
            if not (math.isfinite(first) and math.isfinite(second)):
                raise ValueError("not a normal number")
            return first, expression[index], second
    raise ValueError("no operator")


def calculate(first, operator, second):
    """Apply the operator to the two numbers."""
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    return first / second


def respond_calculator(text):
    """Return the answer or a friendly error message."""
    try:
        result = calculate(*parse_expression(text))
    except ZeroDivisionError:
        return "I can't divide by zero. Try a different number."
    except ValueError:
        return "Please use this format: calculate 12 + 8"
    return f"The result is {result:.10g}"
