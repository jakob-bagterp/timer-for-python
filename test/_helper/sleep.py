import time


def sleep_at_least(seconds: float) -> None:
    """Sleep for at least the given number of seconds as measured by `time.perf_counter_ns()`, the same clock as the Timer uses.

    On some platforms, notably Windows with Python 3.10, `time.sleep()` can return before the requested interval has passed according to the high-resolution performance counter. For instance, a 1 millisecond sleep has been measured as 178 microseconds, which makes the Timer report the elapsed time in microseconds instead of milliseconds."""

    end_time = time.perf_counter_ns() + int(seconds * 1_000_000_000)
    while (remaining_time := end_time - time.perf_counter_ns()) > 0:
        time.sleep(remaining_time / 1_000_000_000)
