from pyshield.core import safe_eval

print("Тест 1:", safe_eval("abs(-7)"))  # Ожидается: 7

try:
    safe_eval("__import__('os').system('echo hacked')")
except ValueError as e:
    print("Тест 2 (перехват):", e)
