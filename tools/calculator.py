import math

def calculator(expression: str) -> str:
    """Safely evaluate math expressions"""
    try:
        # Safe math operations only
        allowed = {
            'abs': abs, 'round': round,
            'sqrt': math.sqrt, 'pow': math.pow,
            'sin': math.sin, 'cos': math.cos,
            'log': math.log, 'pi': math.pi,
            'e': math.e
        }
        
        result = eval(expression, {"__builtins__": {}}, allowed)
        return f"🧮 Calculation: {expression} = {result}"
    except Exception as e:
        return f"Calculation error: {str(e)}"