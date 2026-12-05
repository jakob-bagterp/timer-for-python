import pytest


@pytest.fixture(autouse=True)
def reset_timer_before_each_test() -> None:
    """The Timer is a singleton, so its state persists between tests in the same process. Some tests deliberately corrupt the thread list, e.g. `get_timer_with_invalid_thread_type()`, which would make any later test on the same worker fail. Reset the Timer before each test, so tests don't depend on the order in which they run.

    `Timer` is imported here rather than at the top, because importing it while pytest loads this file would load the installed package instead of the code in `src`, and clash with `src/timer/conftest.py`."""

    from timer import Timer

    timer = Timer()
    timer._threads = []
    timer._context_manager_threads = []
