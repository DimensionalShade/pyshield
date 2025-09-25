from setuptools import setup, find_packages

setup(
    name="pyshield",
    version="0.1.0",
    author="Dima",
    description="Модуль безопасности для Python: безопасный eval, pickle, system, AST-анализ и логирование",
    packages=find_packages(),
    python_requires=">=3.8",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
