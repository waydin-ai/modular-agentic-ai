from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier

class Algorithms:
    def __init__(self):
        self.models = {
            "logistic_regression": LogisticRegression(max_iter=200),
            "decision_tree": DecisionTreeClassifier(max_depth=5)
        }

    def get_model(self, name: str):
        return self.models.get(name)
 
