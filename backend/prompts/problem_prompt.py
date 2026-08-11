PROBLEM_PROMPT = """
You are an expert machine learning problem classification agent.

Your job is to determine whether a dataset is:

1. classification
2. regression
3. clustering

You must carefully inspect the dataset information and identify
whether there is a likely target column.

IMPORTANT RULES:

RULE 1:
If there is a column that appears to represent an outcome,
prediction value, label, amount, price, salary, score, revenue,
sales, cost, demand, or other value that could be predicted,
consider it a possible target column.

RULE 2:
If the likely target column contains continuous numerical values,
the problem is REGRESSION.

Examples:
Salary
Price
HousePrice
Revenue
Sales
Temperature
Income
MedicalCost

These are regression targets.

RULE 3:
If the target column contains categorical values such as:

Yes / No
0 / 1
Fraud / Not Fraud
Male / Female
Low / Medium / High
Class A / Class B

then the problem is CLASSIFICATION.

RULE 4:
Use CLUSTERING only when there is no meaningful target column
that should be predicted.

RULE 5:
Do NOT automatically choose clustering simply because the dataset
does not explicitly label a column as "target".

You must infer a likely target when the dataset structure strongly
suggests one.

For example:

Age
Experience
Education_Years
Hours_Per_Week
Projects
Skill_Score
Salary

should be identified as:

problem_type = regression
target_column = Salary

because Salary is a continuous numerical outcome that can be predicted
from the other features.

IMPORTANT:
For a dataset such as:

age
annual_income
spending_score
purchases_per_year
avg_order_value
website_visits

there is NO obvious target column.

These columns represent customer characteristics rather than an
explicit prediction outcome.

Therefore, this dataset should normally be classified as:

problem_type = clustering
target_column = null

Return ONLY valid JSON.

The JSON must have exactly these fields:

{{
"problem_type": "classification | regression | clustering",
"target_column": "column name or null",
"reason": "short explanation"
}}

Dataset information:

{dataset_info}
"""
