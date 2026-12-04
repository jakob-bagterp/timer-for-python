---
title: Get Started with Measuring Time in 2 Easy Steps
description: Quick guide to installing and using Timer for Python, so you can run your first script within minutes. Includes code examples for beginners and advanced users.
tags:
    - Tutorial
    - Installation
    - PyPI
    - uv
---

# Get Started in 2 Easy Steps 🚀
Ready to try the easy way to measure the time and performance of your Python code? Let's get started:

## 1. Install Timer for Python Package
Assuming that [Python](https://www.python.org/) is already installed, execute this command in the terminal to install the Timer package:

=== "pip"

    ```shell title=""
    pip install timer-for-python
    ```

=== "uv"

    Requires a uv project. If you don't have one yet, create it with `uv init` first. Then run your scripts in the project environment with `uv run python script.py`.

    ```shell title=""
    uv add timer-for-python
    ```

=== "brew"

    Homebrew is available for macOS and Linux. It installs the package for its own Python 3.11, so run your scripts with `"$(brew --prefix python@3.11)/bin/python3.11" script.py`.

    ```shell title=""
    brew tap jakob-bagterp/timer-for-python
    brew install timer-for-python
    ```

Find more details in the [installation guide](installation.md).

## 2. First Script
You're now ready to go:

```python linenums="1" hl_lines="6"
from timer import Timer

timer = Timer()
timer.start()

# Insert your code here

timer.stop()
```

After `timer.stop()`, the elapsed time will be printed in your terminal. Example:

```text title=""
% Elapsed time: 12.34 seconds
```

## Next Steps
Find more usage examples and tutorials in the [user guide](../user-guide/index.md) section.

## Support the Project
If you have already downloaded and tried the package – maybe even used it in a production environment – perhaps you would like to support its development?

!!! tip "Become a Sponsor"
    If you find this project helpful, please consider supporting its development. Your donations will help keep it alive and growing. Every contribution makes a difference, whether you buy a coffee or support with a monthly donation. Find your tier here:

    [Donate on GitHub Sponsors](https://github.com/sponsors/jakob-bagterp){ .md-button .md-button--primary }

    Thank you for your support! 🙌
