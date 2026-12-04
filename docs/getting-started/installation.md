---
title: How to Install
description: Learn how to install Timer for Python using PyPI, uv, or Homebrew package managers. Quick installation guide and step-by-step instructions.
tags:
    - Installation
    - PyPI
    - uv
    - Homebrew
---

# How to Install
## Prerequisites
* [Python 3.10 or higher](https://www.python.org)
* Linux, macOS, or Windows operating system

Assuming that Python is installed already, you can install Timer with any of the following package managers: PyPI, uv, or Homebrew.

## PyPI
For [PyPI](https://pypi.org/project/timer-for-python/), execute this command in the terminal:

```shell title=""
pip install timer-for-python
```

Keep the package up to date with this command:

```shell title=""
pip install --upgrade timer-for-python
```

## uv
If you use the [uv](https://docs.astral.sh/uv/) package and project manager, execute this command in the terminal to add Timer as a dependency to your project:

```shell title=""
uv add timer-for-python
```

Keep the package up to date with this command:

```shell title=""
uv sync --upgrade-package timer-for-python
```

Alternatively, install Timer directly into the current virtual environment without updating the project's dependencies:

```shell title=""
uv pip install timer-for-python
```

## Homebrew
If you already have installed the [Homebrew](https://brew.sh) package manager for Mac and Linux, execute this terminal command to tap and install Timer:

```shell title=""
brew tap jakob-bagterp/timer-for-python
brew install timer-for-python
```

Use the same commands to keep the package up to date with Homebrew.
