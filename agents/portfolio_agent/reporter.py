import datetime

class Reporter:
    def generate_report(self, formatted_text: str):
        """
        Wrap formatted text into a stakeholder-ready report.
        """
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        return f"Report generated on {timestamp}\n\n{formatted_text}"

