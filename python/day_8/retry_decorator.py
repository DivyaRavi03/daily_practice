import functools
import time
def retry(times, backoff, exceptions):    # layer 1: takes the settings
    def decorator(func):                  # layer 2: the timer shape
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(times):     # layer 3: runs on each call
                try:
                    results = func(*args, **kwargs)
                    return results

                except exceptions as e:
                    last_error = e
                    if attempt < (times-1):
                        wait = backoff*2**attempt
                        print(f" Attempt {attempt + 1} failed: {e}. Retrying in {wait}s")
                        time.sleep(wait)
            raise last_error
        return wrapper
    return decorator

import time

attempts = {"count": 0}

@retry(times=3, backoff=0.1, exceptions=(ConnectionError,))
def flaky():
    attempts["count"] += 1
    if attempts["count"] < 3:
        raise ConnectionError("server busy")
    return "ok"

assert flaky() == "ok"
assert attempts["count"] == 3              # failed twice, then succeeded

calls = {"count": 0}

@retry(times=3, backoff=0.1, exceptions=(ConnectionError,))
def always_fails():
    calls["count"] += 1
    raise ConnectionError("down")

start = time.time()
try:
    always_fails()
    assert False, "Expected ConnectionError"
except ConnectionError:
    pass
assert calls["count"] == 3
assert time.time() - start >= 0.3          # waited 0.1 + 0.2, no wait after the last

wrong = {"count": 0}

@retry(times=3, backoff=0.1, exceptions=(ConnectionError,))
def bad_input():
    wrong["count"] += 1
    raise ValueError("bad input")

try:
    bad_input()
    assert False, "Expected ValueError"
except ValueError:
    pass
assert wrong["count"] == 1                 # not in exceptions: no retry

assert flaky.__name__ == "flaky"

print("All tests passed!")