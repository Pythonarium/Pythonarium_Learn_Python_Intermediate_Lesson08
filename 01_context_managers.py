"""Point 1: Context Managers (guaranteed cleanup with `with`)."""

from contextlib import contextmanager


class SafeSession:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        print(f"[enter] opening {self.name}")
        return self

    def __exit__(self, exc_type, exc, tb):
        print(f"[exit]  closing {self.name} (error={exc_type})")
        return False  # do not swallow exceptions


@contextmanager
def managed_task(label):
    print(f"[start] {label}")
    try:
        yield label
    finally:
        print(f"[clean] {label} finished")


if __name__ == "__main__":
    with SafeSession("db-conn") as session:
        print(f"working inside {session.name}")

    print("---")
    try:
        with managed_task("export") as task:
            print(f"running {task}")
            raise RuntimeError("disk full")
    except RuntimeError as err:
        print(f"caught: {err}")
