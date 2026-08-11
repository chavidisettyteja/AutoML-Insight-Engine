from prompts.insight_prompt import INSIGHT_PROMPT


def insight_agent(
    result,
    ask_llm
):

    prompt = INSIGHT_PROMPT.format(
        problem=result["problem"],
        best_model=result["best_model"],
        metrics=result["metrics"],
        all_results=result["all_results"]
    )

    response = ask_llm(prompt)

    return response