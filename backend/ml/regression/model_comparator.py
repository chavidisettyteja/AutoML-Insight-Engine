from ml.regression.training_pipeline import (
    train_regression_model
)


def compare_regression_models(
    df,
    target_column,
    algorithms
):

    all_results = []

    trained_models = {}

    for algorithm in algorithms:

        output = train_regression_model(
            df,
            target_column,
            algorithm
        )

        all_results.append(
            output["results"]
        )

        trained_models[algorithm] = (
            output["pipeline"]
        )

    # --------------------------------
    # Sort by RMSE
    # Lower RMSE = better
    # --------------------------------

    all_results.sort(
        key=lambda x: x["rmse"]
    )

    # --------------------------------
    # Best model
    # --------------------------------

    best_result = all_results[0]

    best_algorithm = best_result[
        "algorithm"
    ]

    best_model = trained_models[
        best_algorithm
    ]

    return {

        "best_algorithm": best_algorithm,

        "best_model": best_model,

        "best_result": best_result,

        "all_results": all_results
    }