class Formatter:
    def format(self, package: dict):
        """
        Format package into structured sections (executive summary, methods, results).
        """
        return f"""
        ## Executive Summary
        Research Findings: {len(package['research']['summaries'])} papers reviewed.
        
        ## Methods
        Analysis models: {list(package['analysis'].keys())}
        
        ## Results
        Metrics: {package['analysis']}
        """

