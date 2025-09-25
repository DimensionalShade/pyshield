from pyshield.ast_guard import analyze_code

print("Тест 1:", analyze_code("x = 5 + 3"))  # Ожидается: True

try:
    analyze_code("import os")
except SyntaxError as e:
    print("Тест 2 (перехват):", e)

try:
    analyze_code("exec('print(123)')")
except SyntaxError as e:
    print("Тест 3 (перехват):", e)
