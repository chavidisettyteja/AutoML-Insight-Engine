from agents.algorithm_agent import algorithm_agent

from ml.regression.model_comparator import (
    compare_regression_models
)

from core.result_formatter import (
    format_automl_result
)

def run_regression_pipeline(
    df,
    dataset_info,
    problem,
    ask_llm
):

    print("\nREGRESSION PIPELINE")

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

    comparison = compare_regression_models(
        df,
        problem["target_column"],
        algorithms
    )

    # -----------------------------
    # Final result
    # -----------------------------

    return format_automl_result(
    problem,
    comparison
    )