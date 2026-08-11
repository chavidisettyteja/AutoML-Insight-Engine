from agents.algorithm_agent import algorithm_agent

from ml.classification.model_comparator import (
    compare_classification_models
)

from core.result_formatter import (
    format_automl_result
)

def run_classification_pipeline(
    df,
    dataset_info,
    problem,
    ask_llm
):

    print("\nCLASSIFICATION PIPELINE")

    print(
        "Target:",
        problem["target_column"]
    )

    # -----------------------------
    # Algorithm recommendation
    # -----------------------------

    recommendation = algorithm_agent(
        dataset_info,
        problem,
        ask_llm
    )

    print("\nALGORITHM RECOMMENDATION")

    print(recommendation)

    algorithms = recommendation[
        "recommended_algorithms"
    ]

    # -----------------------------
    # Train + compare
    # -----------------------------

    comparison = compare_classification_models(
        df,
        problem["target_column"],
        algorithms
    )

    return format_automl_result(
    problem,
    comparison
    )