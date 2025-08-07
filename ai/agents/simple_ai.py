import random

class SimpleAIAgent:
    def decide(self, sensors):
        return random.choice(["UP", "DOWN", "LEFT", "RIGHT"])
