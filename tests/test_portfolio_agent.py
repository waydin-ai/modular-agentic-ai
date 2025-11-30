import pytest
from agents.portfolio_agent.assembler import Assembler
from agents.portfolio_agent.formatter import Formatter
from agents.portfolio_agent.reporter import Reporter
from agents.portfolio_agent.evaluator import PortfolioEvaluator

@pytest.fixture
def sample_inputs():
    research_output = {"summaries": ["Summary A"], "citations": ["Citation A"]}
    analysis_output = {"decision_tree": {"metrics": {"accuracy": 0.85}, "passed": True}}
    return research_output, analysis_output

def test_assembler(sample_inputs):
    research, analysis = sample_inputs
    assembler = Assembler()
    package = assembler.assemble(research, analysis)
    assert "research" in package and "analysis" in package

def test_formatter(sample_inputs):
    research, analysis = sample_inputs
    assembler = Assembler()
    package = assembler.assemble(research, analysis)
    formatter = Formatter()
    formatted = formatter.format(package)
    assert "Executive Summary" in formatted

def test_reporter():
    reporter = Reporter()
    report = reporter.generate_report("Test content")
    assert "Report generated on" in report

def test_evaluator():
    evaluator = PortfolioEvaluator()
    report = "## Executive Summary\n## Methods\n## Results"
    result = evaluator.evaluate(report)
    assert result["passed"] is True

