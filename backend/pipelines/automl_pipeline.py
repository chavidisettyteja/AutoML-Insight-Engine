from agents.problem_agent import problem_agent

from pipelines.classification_pipeline import (
run_classification_pipeline
)

from pipelines.regression_pipeline import (
run_regression_pipeline
)

from pipelines.clustering_pipeline import (
run_clustering_pipeline
)

from agents.insight_agent import insight_agent

def run_automl_pipeline(
df,
dataset_info,
ask_llm
):

    
    # -----------------------------
    # STEP 1
    # Detect problem
    # -----------------------------

    problem = problem_agent(
        dataset_info,
        ask_llm
    )

    print("\n==============================")
    print("PROBLEM DETECTION")
    print("==============================")
    print(problem)

    problem_type = problem["problem_type"]

    # -----------------------------
    # STEP 2
    # Route problem
    # -----------------------------

    if problem_type == "classification":

        result = run_classification_pipeline(
            df,
            dataset_info,
            problem,
            ask_llm
        )

    elif problem_type == "regression":

        result = run_regression_pipeline(
            df,
            dataset_info,
            problem,
            ask_llm
        )

    elif problem_type == "clustering":

        result = run_clustering_pipeline(
            df,
            dataset_info,
            problem
        )

    else:

        raise ValueError(
            f"Unsupported problem type: {problem_type}"
        )

    # -----------------------------
    # STEP 3
    # Ensure problem information
    # exists for every pipeline
    # -----------------------------

    result["problem"] = problem

    # -----------------------------
    # STEP 4
    # Generate AI insight
    # -----------------------------

    insight = insight_agent(
        result,
        ask_llm
    )

    # -----------------------------
    # STEP 5
    # Final unified response
    # -----------------------------

    return {
        **result,
        "ai_insight": insight
    }
    
