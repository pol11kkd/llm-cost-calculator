from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="llm-cost-calculator",
    version="0.1.0",
    author="AI Dev Tools",
    author_email="ai.dev.tools@example.com",
    description="Calculate LLM API costs accurately",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/pol11kkd/llm-cost-calculator",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.10",
    install_requires=[
        "tiktoken>=0.7.0",
        "click>=8.1.0",
    ],
    entry_points={
        "console_scripts": [
            "llm-cost=llm_cost.cli:main",
        ],
    },
    extras_require={
        "dev": ["pytest>=7.0", "black", "ruff"],
    },
)
