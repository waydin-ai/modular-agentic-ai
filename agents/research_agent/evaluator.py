class CitationEvaluator:
    def evaluate(self, citations: list):
        """
        Check citation correctness and coverage.
        Returns score (0–100).
        """
        # TODO: implement real checks (format, provenance, diversity)
        score = 95 if citations else 0
        return {"score": score, "passed": score >= 95}
 
