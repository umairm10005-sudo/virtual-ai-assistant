"""Help text."""

# A dictionary of command -> description.
COMMANDS = {
    "hello": "say hi",
    "time": "show the current time",
    "date": "show today's date",
    "calculate 12 + 8": "add, subtract, multiply or divide (+ - * /)",
    "joke": "tell a joke",
    "quote": "motivational quote",
    "fact": "random fact",
    "game": "number guessing game",
    "recommend": "suggest an activity for this time of day",
    "perceptron": "single-neuron demo",
    "help": "show this list",
    "exit / quit / bye": "close the assistant",
}


def print_help():
    """Print every supported command."""
    for command, description in COMMANDS.items():
        print(f"  {command:<18} {description}")
