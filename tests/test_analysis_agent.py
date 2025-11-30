import pytest
from sklearn.datasets import load_breast_cancer
from agents.analysis_agent.algorithms import Algorithms
from agents.analysis_agent.benchmarker import Benchmarker
from agents.analysis_agent.evaluator import Evaluator

@pytest.fixture
def dataset():
    data = load_breast_cancer()
    return data.data, data.target

def test_algorithms_get_model():
    algo = Algorithms()
    assert algo.get_model("logistic_regression") is not None
    assert algo.get_model("decision_tree") is not None

def test_benchmarker(dataset):
    X, y = dataset
    algo = Algorithms()
    benchmarker = Benchmarker()
    metrics = benchmarker.run(algo.get_model("logistic_regression"), X, y)
    assert "accuracy" in metrics
    assert metrics["accuracy"] >= 0

def test_evaluator_pass_fail(dataset):
    X, y = dataset
    algo = Algorithms()
    benchmarker = Benchmarker()
    evaluator = Evaluator()
    metrics = benchmarker.run(algo.get_model("decision_tree"), X, y)
    result = evaluator.evaluate(metrics)
    assert "passed" in result

