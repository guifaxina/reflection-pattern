import pandas as pd

from llm import generate_chart_code
from executor import execute_code
from evaluator import evaluate_file

df = pd.read_csv("coffee_sales.csv")

instruction = "Create a bar chart comparing total revenue by coffee type."
out_path_v1 = "chart_v1.png"

code_v1 = generate_chart_code(
    user_instruction=instruction, columns=list(df.columns), out_path_v1=out_path_v1
)

# print(code_v1)

execute_code(code_v1, df)

code_v2 = evaluate_file(
    path=out_path_v1,
    original_code=code_v1,
    out_path_v2="code_v2.png",
    instruction=instruction,
)

execute_code(code_v2, df)
