from pyshield.safe_pickle import safe_loads
import pickle

# Безопасный объект
data = pickle.dumps({"x": 42})
print("Тест 1:", safe_loads(data))  # Ожидается: {'x': 42}

# Опасный объект
class Evil:
    def __reduce__(self):
        return (__import__, ("os",))

evil_data = pickle.dumps(Evil())

try:
    safe_loads(evil_data)
except pickle.UnpicklingError as e:
    print("Тест 2 (перехват):", e)
