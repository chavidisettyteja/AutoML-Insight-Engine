import json

from prompts.problem_prompt import PROBLEM_PROMPT


def problem_agent(dataset_info, ask_llm):

    # ---------------------------------
    # STEP 1
    # Prepare prompt
    # ---------------------------------

    prompt = PROBLEM_PROMPT.format(
        dataset_info=dataset_info
    )

    # ---------------------------------
    # STEP 2
    # Ask LLM
    # ---------------------------------

    response = ask_llm(prompt)

    if not response:

        raise ValueError(
            "Problem detection agent returned an empty response."
        )

    # ---------------------------------
    # STEP 3
    # Clean response
    # ---------------------------------

    response = response.strip()

    response = response.replace(
        "```json",
        ""
    )

    response = response.replace(
        "```",
        ""
    )

    response = response.strip()

    # ---------------------------------
    # STEP 4
    # Parse JSON
    # ---------------------------------

    try:

        result = json.loads(response)

    except json.JSONDecodeError as e:

        raise ValueError(
            f"Problem detection agent returned "
            f"invalid JSON: {response}"
        ) from e

    # ---------------------------------
    # STEP 5
    # Get dataset columns
    # ---------------------------------

    columns = dataset_info.get(
        "columns",
        []
    )

    if not isinstance(columns, list):

        columns = list(columns) if columns else []

    # ---------------------------------
    # STEP 6
    # Validate problem type
    # ---------------------------------

    problem_type = result.get(
        "problem_type"
    )

    valid_problem_types = [
        "classification",
        "regression",
        "clustering"
    ]

    if problem_type not in valid_problem_types:

        raise ValueError(
            f"Invalid problem type returned "
            f"by LLM: {problem_type}"
        )

    # ---------------------------------
    # STEP 7
    # Get target
    # ---------------------------------

    target_column = result.get(
        "target_column"
    )

    # ---------------------------------
    # STEP 8
    # Validate target exists
    # ---------------------------------

    if target_column is not None:

        if target_column not in columns:

            print(
                f"WARNING: LLM selected invalid "
                f"target column: {target_column}"
            )

            target_column = None

    # ---------------------------------
    # STEP 9
    # Clustering cannot have target
    # ---------------------------------

    if problem_type == "clustering":

        target_column = None

    # ---------------------------------
    # STEP 10
    # If supervised problem has no target
    # ---------------------------------

    if problem_type in [
        "classification",
        "regression"
    ]:

        if target_column is None:

            # Do NOT silently convert to clustering.
            # The LLM made a supervised decision but
            # could not provide a valid target.

            raise ValueError(
                f"Problem detected as "
                f"{problem_type}, but no valid "
                f"target column was found."
            )

    # ---------------------------------
    # STEP 11
    # Build final result
    # ---------------------------------

    final_result = {

        "problem_type":
            problem_type,

        "target_column":
            target_column,

        "reason":
            result.get(
                "reason",
                "Problem detected from dataset structure."
            )
    }

    # ---------------------------------
    # STEP 12
    # Debug output
    # ---------------------------------

    print("\n==============================")
    print("PROBLEM DETECTION")
    print("==============================")

    print(final_result)

    return final_result