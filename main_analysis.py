from agents.analysis_agent.algorithms import Algorithms
from agents.analysis_agent.benchmarker import Benchmarker
from agents.analysis_agent.evaluator import Evaluator
from agents.analysis_agent.visualizer import Visualizer
from sklearn.datasets import load_breast_cancer

def run_analysis_agent():
    # Load sample dataset
    data = load_breast_cancer()
    X, y = data.data, data.target

    algo = Algorithms()
    benchmarker = Benchmarker()
    evaluator = Evaluator()
    visualizer = Visualizer()

    results = {}
    for name, model in algo.models.items():
        metrics = benchmarker.run(model, X, y)
        eval_result = evaluator.evaluate(metrics)
        results[name] = eval_result
        visualizer.plot_metrics(metrics, name)

    return results

if __name__ == "__main__":
    output = run_analysis_agent()
    print(output)
