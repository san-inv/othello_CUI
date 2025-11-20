"""Setup configuration for Othello Game"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="othello-game",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A command-line Othello game with AI opponent using Minimax algorithm",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/othello-game",
    py_modules=["othello", "run_othello"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Games/Entertainment :: Board Games",
    ],
    python_requires=">=3.6",
    entry_points={
        "console_scripts": [
            "othello=run_othello:play_game",
        ],
    },
    keywords="othello game ai minimax cli",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/othello-game/issues",
        "Source": "https://github.com/yourusername/othello-game",
    },
)
