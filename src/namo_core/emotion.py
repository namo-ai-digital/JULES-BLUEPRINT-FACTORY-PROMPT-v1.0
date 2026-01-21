from typing import Dict, Any

class EmotionalEngine:
    """
    Simulates emotional states to modulate system responses.
    """
    def __init__(self):
        self.state = {
            "joy": 0.5,
            "trust": 0.5,
            "fear": 0.0,
            "surprise": 0.0
        }

    def process_stimulus(self, stimulus: Dict[str, Any]) -> Dict[str, float]:
        """
        Updates emotional state based on input stimulus.
        """
        sentiment = stimulus.get("sentiment", 0.0) # -1.0 to 1.0

        if sentiment > 0:
            self.state["joy"] += sentiment * 0.1
            self.state["trust"] += 0.05
        elif sentiment < 0:
            self.state["fear"] += abs(sentiment) * 0.1
            self.state["joy"] -= abs(sentiment) * 0.05

        # Normalize
        for k in self.state:
            self.state[k] = max(0.0, min(1.0, self.state[k]))

        return self.state
