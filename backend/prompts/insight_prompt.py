INSIGHT_PROMPT = """
You are an expert machine learning analyst.

Analyze the following AutoML results.

Problem:
{problem}

Best Model:
{best_model}

Best Model Metrics:
{metrics}

All Model Results:
{all_results}

Instructions:

1. Explain which model performed best.

2. Explain why it is the best based only on the provided metrics.

3. Compare the best model with the other models.

4. Mention important performance differences.

5. Do not invent dataset characteristics.

6. Do not invent feature importance.

7. Do not claim causation.

8. Do not modify or fabricate metric values.

9. Keep the explanation concise and understandable.

Return ONLY the analysis.
"""