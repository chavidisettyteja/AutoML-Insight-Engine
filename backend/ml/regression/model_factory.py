from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor


def create_regression_model(algorithm):

    if algorithm == "Linear Regression":

        return LinearRegression()

    elif algorithm == "Decision Tree Regressor":

        return DecisionTreeRegressor(
            random_state=42
        )

    elif algorithm == "Random Forest Regressor":

        return RandomForestRegressor(
            n_estimators=100,
            random_state=42
        )

    elif algorithm == "XGBoost Regressor":

        return XGBRegressor(
            n_estimators=100,
            random_state=42
        )

    else:

        raise ValueError(
            f"Unsupported regression algorithm: {algorithm}"
        )