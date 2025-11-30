class Assembler:
    def assemble(self, research_output: dict, analysis_output: dict):
        """
        Combine research summaries + analysis metrics into a unified package.
        """
        return {
            "research": research_output,
            "analysis": analysis_output
        }

