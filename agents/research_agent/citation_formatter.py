class CitationFormatter:
    def format(self, documents: list):
        """
        Format citations with provenance metadata.
        """
        citations = []
        for doc in documents:
            citations.append(f"{doc['title']} ({doc['source']})")
        return citations
 
