def compare_classification_models(
    df,
    target_column,
    algorithms
):

    from ml.classification.training_pipeline import (
        train_classification_model
    )

    all_results = []

    trained_models = {}

    for algorithm in algorithms:

        output = train_classification_model(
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

    all_results.sort(
        key=lambda x: x["f1_score"],
        reverse=True
    )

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