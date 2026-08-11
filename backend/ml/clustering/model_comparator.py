from ml.clustering.training_pipeline import (
    train_clustering_model
)


def compare_clustering_models(
    df,
    algorithms
):

    results = []

    for algorithm in algorithms:

        try:

            output = train_clustering_model(
                df,
                algorithm
            )

            # Make sure metrics are numeric
            silhouette = output.get(
                "silhouette_score"
            )

            davies_bouldin = output.get(
                "davies_bouldin_score"
            )

            calinski = output.get(
                "calinski_harabasz_score"
            )

            # Ignore invalid models
            if (
                silhouette is None
                or davies_bouldin is None
                or calinski is None
            ):
                continue

            if silhouette == -1:
                continue

            results.append(output)

        except Exception as e:

            print(
                f"Error training {algorithm}: {e}"
            )

    if not results:

        raise ValueError(
            "No valid clustering model "
            "could produce meaningful clusters."
        )

    # --------------------------------
    # Select best model
    # --------------------------------
    #
    # Higher silhouette is better
    # Lower Davies-Bouldin is better
    # Higher Calinski-Harabasz is better
    #
    # Primary metric:
    # Silhouette Score
    # --------------------------------

    best_model = max(
        results,
        key=lambda x: float(
            x["silhouette_score"]
        )
    )

    return {

        "best_model":
            best_model["algorithm"],

        "metrics":
            best_model,

        "all_results":
            results
    }