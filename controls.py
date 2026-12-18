"""Negative controls, in memory only, for the finite author checks."""

from pathlib import Path


def reject(filename, old, new, label):
    s = Path(filename).read_text()
    assert s.count(old) == 1
    try:
        exec(compile(s.replace(old, new), filename, "exec"), {"__name__": "__main__"})
    except AssertionError:
        print("rejected:", label)
        return
    raise AssertionError("control passed: " + label)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    reject(
        "current_check.py",
        "touched |= 1 << i",
        "touched |= 0",
        "missing ghost contacts",
    )
    reject(
        "current_check.py", "w0 * ratio**2", "w0 * ratio", "one ratio with two fields"
    )
    reject("current_check.py", "(a - 1) ** 2", "0", "removing positive even currents")
    reject("graph_check.py", "p * hits", "hits", "missing contact factor")
    reject("graph_check.py", "len(valid) <= cap", "len(valid) <= 1", "unique reversal")
    reject(
        "geometry_check.py", "radius - b - c + a", "radius - b + c + a", "wrong fold"
    )
