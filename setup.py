from setuptools import setup, find_packages

setup(
    name="modular-agentic-ai",
    version="0.1.0",
    description="Modular agentic AI system with governance, analysis, and portfolio reporting",
    author="Waydin",
    packages=find_packages(include=["agents", "orchestrator", "tests"]),
    install_requires=[
        "numpy==1.26.4",
        "pandas==2.2.2",
        "scikit-learn==1.5.0",
        "matplotlib==3.9.0",
        "pytest==8.3.1",
        "flake8==7.1.0",
        "markdown==3.6",
        "pyyaml==6.0.2",
    ],
    classifiers=[
        "Programming Language :: Python :: 3.10",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.10",
)
