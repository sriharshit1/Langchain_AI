import math
import re

def calculator(expression: str) -> str:
    allowed_pattern = r"^[\d\s\+\-\*\/\%\.\(\)\^a-zA-Z_,]+$"

    if not re.match(allowed_pattern, expression.strip()):
        return "Error: Invalid expression"

    safe_namespace = {
        "__builtins__": {},
        **{name: getattr(math, name) for name in dir(math) if not name.startswith("_")},
        "abs": abs,
        "round": round,
        "pow": pow,
    }

    expression = expression.replace("^", "**")

    try:
        result = eval(expression, safe_namespace)
        if isinstance(result, float) and result.is_integer():
            return str(int(result))
        return str(result)
    except Exception as e:
        return f"Error: {e}"