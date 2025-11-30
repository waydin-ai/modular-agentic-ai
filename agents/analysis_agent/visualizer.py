import matplotlib.pyplot as plt

class Visualizer:
    def plot_metrics(self, metrics: dict, model_name: str):
        """
        Create bar chart of evaluation metrics.
        """
        plt.bar(metrics.keys(), metrics.values())
        plt.title(f"Performance of {model_name}")
        plt.ylabel("Score")
        plt.show()
 
