from setuptools import setup, find_packages

setup(
    name="skilllog",
    version="1.0.0",
    description="Seguimiento de aprendizaje de habilidades con tiempo invertido",
    author="Jazmín",
    packages=find_packages(),
    entry_points={'console_scripts': ['skilllog=src.cli:main']},
    python_requires='>=3.8',
)
