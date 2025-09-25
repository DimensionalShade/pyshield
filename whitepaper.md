# PyShield: Модуль безопасности для Python

## Цель
PyShield — это модуль для безопасного выполнения кода, защиты от инъекций, контроля системных вызовов и логирования. Он предназначен для использования в средах, где требуется строгий контроль над поведением Python-скриптов.

## Модули

- `core.py`: безопасный `eval`, разрешающий только базовые функции.
- `safe_pickle.py`: защищённая десериализация, блокирующая произвольные классы.
- `system_guard.py`: фильтрация системных команд через `os.system` и `subprocess`.
- `ast_guard.py`: статический анализ AST на наличие `import`, `eval`, `exec`.
- `logger.py`: централизованное логирование событий безопасности.

## Примеры использования

```python
from pyshield import safe_eval, safe_loads, guarded_system, analyze_code

safe_eval("abs(-5)")  # ✅
safe_loads(pickle_data)  # ✅
guarded_system("echo Hello")  # ✅
analyze_code("import os")  # ❌ SyntaxError
