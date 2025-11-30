class PortfolioEvaluator:
    def evaluate(self, report: str):
        """
        Check report completeness (executive summary, methods, results).
        """
        sections = ["Executive Summary", "Methods", "Results"]
        passed = all(section in report for section in sections)
        return {"passed": passed, "length": len(report.split())}

