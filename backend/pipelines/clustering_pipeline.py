from ml.clustering.model_comparator import (
    compare_clustering_models
)


def run_clustering_pipeline(
    df,
    dataset_info,
    problem
):

    print("\n==============================")
    print("CLUSTERING PIPELINE")
    print("==============================")

    print(
        "No target column detected."
    )

    algorithms = [

        "K-Means",

        "DBSCAN",

        "Agglomerative Clustering"

    ]

    comparison = compare_clustering_models(
        df,
        algorithms
    )

    print("\n==============================")
    print("MODEL COMPARISON")
    print("==============================")

    for result in comparison[
        "all_results"
    ]:

        print(result)

    print("\n==============================")
    print("BEST MODEL")
    print("==============================")

    print(
        comparison["best_model"]
    )

    return comparison