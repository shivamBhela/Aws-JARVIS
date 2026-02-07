from core.voice_events import on_calculation_result
import re

def calculate(command):
    try:
        expr = command.lower()

        replacements = {
            "plus": "+",
            "minus": "-",
            "into": "*",
            "times": "*",
            "x": "*",
            "divided by": "/"
        }

        for k, v in replacements.items():
            expr = expr.replace(k, v)

        expr = expr.replace("calculate", "").strip()
        expr = re.sub(r"[^0-9+\-*/().]", "", expr)

        result = eval(expr)
        on_calculation_result(result)
        return f"The result is {result}"

    except Exception as e:
        print("Calc error:", e)
        return "I could not calculate that."
