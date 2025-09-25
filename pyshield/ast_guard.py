import ast
from pyshield.logger import log_event

FORBIDDEN_NODES = (ast.Import, ast.ImportFrom)

FORBIDDEN_CALLS = ["eval", "exec", "__import__"]

def analyze_code(code_str):
    """
    Анализирует код на наличие запрещённых конструкций.
    """
    tree = ast.parse(code_str)
    for node in ast.walk(tree):
        if isinstance(node, FORBIDDEN_NODES):
            log_event(f"Запрещённый импорт: {type(node).__name__}")
            raise SyntaxError(f"Запрещённая конструкция: {type(node).__name__}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in FORBIDDEN_CALLS:
                log_event(f"Запрещённый вызов: {node.func.id}")
                raise SyntaxError(f"Запрещённый вызов: {node.func.id}")
    return True
