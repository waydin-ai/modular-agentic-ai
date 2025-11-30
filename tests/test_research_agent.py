import pytest
from agents.research_agent.ingestion import IngestionPipeline
from agents.research_agent.summarizer import Summarizer
from agents.research_agent.citation_formatter import CitationFormatter
from agents.research_agent.evaluator import CitationEvaluator

@pytest.fixture
def sample_docs():
    return [
        {"title": "Paper A", "content": "Abstract about climate risk...", "source": "arXiv"},
        {"title": "Paper B", "content": "Abstract about AI governance...", "source": "PubMed"}
    ]

def test_ingestion_fetch_documents():
    ingestion = IngestionPipeline(source="arXiv")
    docs = ingestion.fetch_documents("climate risk", limit=2)
    assert isinstance(docs, list)
    assert "title" in docs[0]
    assert "content" in docs[0]

def test_summarizer(sample_docs):
    summarizer = Summarizer()
    summaries = summarizer.summarize(sample_docs)
    assert len(summaries) == 2
    assert "Summary of Paper A" in summaries[0]

def test_citation_formatter(sample_docs):
    formatter = CitationFormatter()
    citations = formatter.format(sample_docs)
    assert citations[0] == "Paper A (arXiv)"
    assert citations[1] == "Paper B (PubMed)"

def test_citation_evaluator(sample_docs):
    formatter = CitationFormatter()
    citations = formatter.format(sample_docs)
    evaluator = CitationEvaluator()
    result = evaluator.evaluate(citations)
    assert "score" in result
    assert "passed" in result
    assert result["score"] >= 0
 
