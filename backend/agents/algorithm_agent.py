import json

from prompts.algorithm_prompt import ALGORITHM_PROMPT


def algorithm_agent(
    dataset_info,
    problem_info,
    ask_llm
):

    prompt = ALGORITHM_PROMPT.format(
        dataset_info=dataset_info,
        problem_info=problem_info
    )

    response = ask_llm(prompt)

    print("\n========== RAW LLM RESPONSE ==========")
    print(response)
    print("======================================\n")

    response = response.replace(
        "```json",
        ""
    ).replace(
        "```",
        ""
    ).strip()

    result = json.loads(response)

    return result