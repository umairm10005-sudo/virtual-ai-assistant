"""Simple AI, ML and DL demonstrations. Nothing here is trained."""
from datetime import datetime

# Fixed values chosen by hand. A real network would learn them.
WEIGHTS = (0.6, 0.4, -0.5)
BIAS = -2.0
OUTPUT_WEIGHT, OUTPUT_BIAS = 1.0, -0.5


def recommend_activity(hour=None):
    """Rule-based decision using the hour of day.

    ML analogy: like a classifier, it maps an input feature (hour)
    to a category (activity).
    """
    if hour is None:
        hour = datetime.now().hour
    if 5 <= hour < 11:
        return "Good morning! Time for breakfast."
    elif 11 <= hour < 15:
        return "It's around lunchtime. Go and eat something."
    elif 15 <= hour < 19:
        return "A good time to study or take a short walk."
    elif 19 <= hour < 22:
        return "Have dinner and relax."
    return "It's late. Get some rest."


def step(value):
    """Activation function: 1 if the value is above 0, else 0."""
    return 1 if value > 0 else 0


def neuron(inputs, weights, bias):
    """Artificial neuron: weighted sum of inputs plus bias, then activation."""
    total = sum(x * w for x, w in zip(inputs, weights)) + bias
    return total, step(total)


def perceptron_demo():
    """Forward propagation: inputs -> neuron -> second layer -> output."""
    print("Assistant: Will you go out today? Enter three scores from 0 to 10.")
    try:
        inputs = [float(input(f"{label}: ")) for label in
                  ("Free time", "Energy", "Rain")]
    except ValueError:
        print("Assistant: Numbers only. Type 'perceptron' to try again.")
        return
    if not all(0 <= x <= 10 for x in inputs):
        print("Assistant: Scores must be from 0 to 10.")
        return
    total, output = neuron(inputs, WEIGHTS, BIAS)
    # Hidden layer idea: the first output feeds a second neuron.
    _, final = neuron([output], [OUTPUT_WEIGHT], OUTPUT_BIAS)
    print(f"Assistant: Weighted sum + bias = {total:.2f}")
    print(f"Assistant: Neuron output = {output}, final output = {final} "
          f"({'go out' if final else 'stay in'})")
