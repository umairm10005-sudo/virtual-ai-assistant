# Virtual AI Assistant (Mini Alexa)

A text-based, rule-based assistant that runs offline with Python 3 (standard library only).

## Run
    python main.py

## Commands
`hello`, `time`, `date`, `calculate 12 + 8`, `joke`, `quote`, `fact`, `game`,
`recommend`, `perceptron`, `help`, `exit` / `quit` / `bye`

## Concepts
- Rule-based AI and intent recognition: `detect_intent()` in `main.py`
- Classification analogy: `recommend_activity()` in `ai_concepts.py`
- Neuron, activation, forward propagation: `neuron()` and `perceptron_demo()`
- Session memory: the user's name, kept until exit

## Limitations
Matches keywords only, takes one operation per calculation, and saves nothing between runs.
