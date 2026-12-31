"""Quotes, jokes and facts, picked at random (recommendation logic)."""
import random

QUOTES = [
    "Small steps every day add up to big results.",
    "Done is better than perfect.",
    "Every expert was once a beginner.",
    "Mistakes are proof that you are trying.",
    "Start where you are and use what you have.",
]
JOKES = [
    "Why did the developer go broke? They used up all their cache.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "There are 10 kinds of people: those who know binary and those who don't.",
    "Why was the function sad? It never got called.",
    "A SQL query walks up to two tables and asks: may I join you?",
]
FACTS = [
    "The first computer bug logged was a real moth, found in 1947.",
    "Python is named after the comedy group Monty Python.",
    "The perceptron was introduced by Frank Rosenblatt in the 1950s.",
    "Ada Lovelace is often called the first computer programmer.",
    "Honey can stay edible for a very long time when sealed.",
]


def get_random_quote():
    return random.choice(QUOTES)


def get_random_joke():
    return random.choice(JOKES)


def get_random_fact():
    return random.choice(FACTS)
