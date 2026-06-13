import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_chart_code(
    user_instruction: str, columns: list[str], out_path_v1: str
) -> str:
    prompt = f""" 
      You are a python data visualization expert

      Generate python code to create a matplotlib chart

      Rules:
      - Assume a pandas DataFrame named df already exists.
      - Read the first line of the CSV to understand how the data is structured, example: money column is a number, card column is a string
      - Use only pandas and matplotlib.
      - Save the figure as '{out_path_v1}' with dpi=300
      - Do not call plt.show().
      - Always call plt.close().
      - Return only valid Python code.
      - Do not use markdown.
      - Do not wrap the code in backticks.

      Available columns:
      {columns}

      User instruction:
      {user_instruction}
    """

    response = client.responses.create(model="gpt-5-mini", input=prompt)

    return response.output_text
