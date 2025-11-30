class IngestionPipeline:
    def __init__(self, source):
        self.source = source

    def fetch_documents(self, query: str, limit: int = 5):
        """
        Retrieve documents from knowledge base or API.
        Returns a list of raw text + metadata.
        """
        # TODO: integrate arXiv, PubMed, or local corpus
        return [{"title": "Sample Paper", "content": "Abstract text...", "source": "arXiv"}]
 
