from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from xgboost import XGBClassifier


def create_classification_model(
    algorithm
):

    if algorithm == "Logistic Regression":

        return LogisticRegression(
            max_iter=1000
        )

    elif algorithm == "Decision Tree":

        return DecisionTreeClassifier(
            random_state=42
        )

    elif algorithm == "Random Forest":

        return RandomForestClassifier(
            n_estimators=100,
            random_state=42
        )

    elif algorithm == "XGBoost":

        return XGBClassifier(
            n_estimators=100,
            max_depth=6,
            learning_rate=0.1,
            random_state=42,
            eval_metric="logloss"
        )

    else:

        raise ValueError(
            f"Unsupported classification algorithm: {algorithm}"
        )