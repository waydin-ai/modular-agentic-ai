from agents.research_agent.ingestion import IngestionPipeline
from agents.research_agent.summarizer import Summarizer
from agents.research_agent.citation_formatter import CitationFormatter
from agents.research_agent.evaluator import CitationEvaluator

from agents.analysis_agent.algorithms import Algorithms
from agents.analysis_agent.benchmarker import Benchmarker
from agents.analysis_agent.evaluator import Evaluator

from agents.portfolio_agent.assembler import Assembler
from agents.portfolio_agent.formatter import Formatter
from agents.portfolio_agent.reporter import Reporter
from agents.portfolio_agent.evaluator import PortfolioEvaluator

from sklearn.datasets import load_breast_cancer


class OrchestratorPipeline:
    def __init__(self):
        # Research Agent components
        self.ingestion = IngestionPipeline(source="arXiv")
        self.summarizer = Summarizer()
        self.citation_formatter = CitationFormatter()
        self.citation_evaluator = CitationEvaluator()

        # Analysis Agent components
        self.algorithms = Algorithms()
        self.benchmarker = Benchmarker()
        self.analysis_evaluator = Evaluator()

        # Portfolio Agent components
        self.assembler = Assembler()
        self.formatter = Formatter()
        self.reporter = Reporter()
        self.portfolio_evaluator = PortfolioEvaluator()

    def run(self, query: str):
        # --- Research Agent ---
        docs = self.ingestion.fetch_documents(query)
        summaries = self.summarizer.summarize(docs)
        citations = self.citation_formatter.format(docs)
        citation_eval = self.citation_evaluator.evaluate(citations)
        research_output = {
            "summaries": summaries,
            "citations": citations,
            "evaluation": citation_eval
        }

        # --- Analysis Agent ---
        data = load_breast_cancer()
        X, y = data.data, data.target
        analysis_output = {}
        for name, model in self.algorithms.models.items():
            metrics = self.benchmarker.run(model, X, y)
            eval_result = self.analysis_evaluator.evaluate(metrics)
            analysis_output[name] = eval_result

        # --- Portfolio Agent ---
        package = self.assembler.assemble(research_output, analysis_output)
        formatted = self.formatter.format(package)
        report = self.reporter.generate_report(formatted)
        portfolio_eval = self.portfolio_evaluator.evaluate(report)

        return {
            "research": research_output,
            "analysis": analysis_output,
            "portfolio": {"report": report, "evaluation": portfolio_eval}
        }

