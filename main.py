"""Mini Alexa: a rule-based, offline virtual assistant."""
from ai_concepts import perceptron_demo, recommend_activity
from calculator import respond_calculator
from content import get_random_fact, get_random_joke, get_random_quote
from datetime_utils import get_current_date, get_current_time
from game import play_guessing_game
from greetings import build_greeting, get_user_name
from help_menu import print_help

EXIT_WORDS = ("exit", "quit", "bye")


def say(message):
    """Print a reply from the assistant."""
    print(f"Assistant: {message}")


def detect_intent(text):
    """Keyword detection: turn free text into one intent name.

    AI concept: intent recognition with pattern matching.
    ML concept: the if chain classifies input into categories, like a
    hand-written decision tree. Checking for keywords is a very simple
    form of similarity matching.
    """
    words = [word.strip("?!.,") for word in text.split()]
    if any(word in words for word in EXIT_WORDS):
        return "exit"
    if text.startswith("calc"):
        return "calculate"
    for intent in ("help", "time", "date", "joke", "quote", "fact",
                   "game", "recommend", "perceptron"):
        if intent in words:
            return intent
    if any(word in words for word in ("hi", "hello", "hey")):
        return "greeting"
    return "unknown"


def main():
    """Run the input -> match -> respond loop."""
    print("=" * 43)
    print("     MINI ALEXA - VIRTUAL ASSISTANT")
    print("=" * 43)
    # Session memory. ML analogy: stored values are reused later,
    # a bit like a model reusing what it has learned.
    name = get_user_name()
    say(f"Nice to meet you, {name}! Type 'help' to see what I can do.")

    while True:
        text = input("You: ").strip().lower()
        intent = detect_intent(text)

        if intent == "exit":
            break
        elif intent == "greeting":
            say(build_greeting(name))
        elif intent == "help":
            print_help()
        elif intent == "time":
            say(f"It's currently {get_current_time()}, {name}.")
        elif intent == "date":
            say(f"Today is {get_current_date()}.")
        elif intent == "calculate":
            say(respond_calculator(text))
        elif intent == "joke":
            say(get_random_joke())
        elif intent == "quote":
            say(get_random_quote())
        elif intent == "fact":
            say(get_random_fact())
        elif intent == "game":
            play_guessing_game(name)
        elif intent == "recommend":
            say(recommend_activity())
        elif intent == "perceptron":
            perceptron_demo()
        else:
            say("I'm not sure I understood that. Type 'help' to see what I can do.")

    say(f"Goodbye, {name}! Have a great day.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nAssistant: Goodbye!")
