from agents.research_agent.ingestion import IngestionPipeline
from agents.research_agent.summarizer import Summarizer
from agents.research_agent.citation_formatter import CitationFormatter
from agents.research_agent.evaluator import CitationEvaluator

def run_research_agent(query: str):
    ingestion = IngestionPipeline(source="arXiv")
    docs = ingestion.fetch_documents(query)

    summarizer = Summarizer()
    summaries = summarizer.summarize(docs)

    formatter = CitationFormatter()
    citations = formatter.format(docs)

    evaluator = CitationEvaluator()
    eval_result = evaluator.evaluate(citations)

    return {
        "summaries": summaries,
        "citations": citations,
        "evaluation": eval_result
    }

if __name__ == "__main__":
    result = run_research_agent("climate risk models")
    print(result)
 
