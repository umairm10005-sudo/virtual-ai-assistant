"""Greeting and name capture."""


def get_user_name():
    """Ask for the user's name; use 'Friend' if left blank."""
    print("Assistant: Hi! I'm Mini Alexa. What's your name?")
    return input("You: ").strip() or "Friend"


def build_greeting(name):
    """Return a personalised greeting."""
    return f"Hello again, {name}! How can I help?"
