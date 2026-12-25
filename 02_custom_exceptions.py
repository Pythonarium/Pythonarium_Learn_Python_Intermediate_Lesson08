"""Point 2: Custom Exceptions & Exception Chaining."""


class AppError(Exception):
    """Base error for our application domain."""


class NotFoundError(AppError):
    def __init__(self, resource, item_id):
        super().__init__(f"{resource} {item_id!r} not found")
        self.resource = resource
        self.item_id = item_id


class ValidationError(AppError):
    def __init__(self, field, reason):
        super().__init__(f"invalid {field}: {reason}")
        self.field = field


def load_age(raw):
    try:
        age = int(raw)
    except ValueError as exc:
        raise ValidationError("age", "must be a number") from exc
    if age < 0:
        raise ValidationError("age", "must be non-negative")
    return age


if __name__ == "__main__":
    try:
        load_age("abc")
    except ValidationError as err:
        print(f"caught ValidationError -> {err}")
        print(f"root cause -> {type(err.__cause__).__name__}: {err.__cause__}")

    try:
        raise NotFoundError("user", 42)
    except AppError as err:
        print(f"caught AppError -> {err}")
