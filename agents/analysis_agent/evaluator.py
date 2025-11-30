class Evaluator:
    def evaluate(self, metrics: dict):
        """
        Apply thresholds to determine credibility.
        """
        passed = metrics["accuracy"] >= 0.7 and metrics["f1"] >= 0.7
        return {"metrics": metrics, "passed": passed}
 
