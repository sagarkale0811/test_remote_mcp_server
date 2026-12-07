
from langchain.tools import tool


@tool
def calculator(expression: str) -> str:
    """Calculate a mathematical expression.

    Args:
        expression: Mathematical expression, such as 125 * 25.
    """
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Calculation error: {e}"
