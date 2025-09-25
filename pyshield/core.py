from pyshield.logger import log_event

def safe_eval(expr):
    """
    Безопасная версия eval: разрешает только базовые функции.
    """
    allowed_names = {
        "abs": abs,
        "max": max,
        "min": min,
        "sum": sum,
        "len": len,
        "round": round
    }
    code = compile(expr, "<string>", "eval")
    for name in code.co_names:
        if name not in allowed_names:
            log_event(f"Запрещённое имя в eval: {name}")
            raise ValueError(f"Использование '{name}' запрещено")
    return eval(code, {"__builtins__": {}}, allowed_names)
