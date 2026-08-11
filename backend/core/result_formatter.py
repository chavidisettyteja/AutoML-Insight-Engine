def format_automl_result(
    problem,
    comparison
):

    return {

        "problem": problem,

        "best_model": comparison[
            "best_algorithm"
        ],

        "metrics": comparison[
            "best_result"
        ],

        "all_results": comparison[
            "all_results"
        ]
    }