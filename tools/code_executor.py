import math

def execute_code(code: str) -> str:
    try:
        # Restricted environment
        safe_globals = {
            "__builtins__": {},
            "print": print,
            "range": range,
            "len": len,
            "int": int,
            "float": float,
            "str": str,
            "math": math,
        }

        local_vars = {}

        exec(code, safe_globals, local_vars)

        # Return last variable if exists
        if local_vars:
            return str(local_vars)

        return "Code executed successfully."

    except Exception as e:
        return f"Execution error: {str(e)}"