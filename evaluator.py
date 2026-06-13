from pathlib import Path
from llm import client
import re


def evaluate_file(
    path: str, original_code: str, out_path_v2: str, instruction: str
) -> str:
    file = Path(path)

    if not file.exists:
        print("Was not possible to find the file")

    prompt = f""" 
      You are a data visualization expert.
      Your task: critique the attached chart and the original code against the given instruction,
      then return improved matplotlib code.

      Your goal is to improve the chart visualization (if there is room for improvement). Add missing information, adjust spacing, colors, title. 
      Understand what the chart wants to communicate and make your ultimate goal to make sure the chart is achieving its purpose.

      Original code (for context): 
      {original_code}

      OUTPUT FORMAT (STRICT):
        1) After a newline, output ONLY the refined Python code wrapped in:
        <execute_python>
        ...
        </execute_python>

        2) Import all necessary libraries in the code. Don't assume any imports from the original code.

        HARD CONSTRAINTS:
        - Do NOT include Markdown, backticks, or any extra prose.
        - Use pandas/matplotlib only (no seaborn).
        - Assume df already exists; do not read from files.
        - Save to '{out_path_v2}' with dpi=300.
        - Always call plt.close() at the end (no plt.show()).
        - Include all necessary import statements.
       
      Instruction:
      {instruction}
     """

    response = client.responses.create(
        model="gpt-5.4-mini", reasoning={"effort": "medium"}, input=prompt
    )

    print(response.output_text)

    return extract_python_code(response.output_text)


def extract_python_code(llm_output: str) -> str:
    match = re.search(
        r"<execute_python>\s*(.*?)\s*</execute_python>",
        llm_output,
        re.DOTALL,
    )

    if not match:
        raise ValueError("No <execute_python>...</execute_python> block found")

    return match.group(1).strip()
