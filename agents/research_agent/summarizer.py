class Summarizer:
    def summarize(self, documents: list):
        """
        Summarize documents into structured sections.
        """
        summaries = []
        for doc in documents:
            summaries.append(f"Summary of {doc['title']}: {doc['content'][:100]}...")
        return summaries
 
