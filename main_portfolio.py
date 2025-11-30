from agents.portfolio_agent.assembler import Assembler
from agents.portfolio_agent.formatter import Formatter
from agents.portfolio_agent.reporter import Reporter
from agents.portfolio_agent.evaluator import PortfolioEvaluator

def run_portfolio_agent(research_output, analysis_output):
    assembler = Assembler()
    package = assembler.assemble(research_output, analysis_output)

    formatter = Formatter()
    formatted = formatter.format(package)

    reporter = Reporter()
    report = reporter.generate_report(formatted)

    evaluator = PortfolioEvaluator()
    eval_result = evaluator.evaluate(report)

    return {"report": report, "evaluation": eval_result}

if __name__ == "__main__":
    # Dummy inputs for demo
    research_output = {"summaries": ["Paper A summary", "Paper B summary"], "citations": ["A", "B"]}
    analysis_output = {"logistic_regression": {"metrics": {"accuracy": 0.9}, "passed": True}}
    result = run_portfolio_agent(research_output, analysis_output)
    print(result["report"])
    print(result["evaluation"])
