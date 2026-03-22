from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="ltx-cli",
    version="0.1.0",
    author="Yaze Lin",
    author_email="yaze.lin.j303@gmail.com",
    description="Command-line video generation tool using LTX API",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yazelin/ltx-cli",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Multimedia :: Video",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.7",
    install_requires=[
        "requests>=2.25.0",
    ],
    entry_points={
        "console_scripts": [
            "ltx-cli=ltx_cli.cli:main",
        ],
    },
)
