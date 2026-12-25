"""Point 3: Modern Python Type Hints (3.10+ / 3.11)."""

from typing import Protocol, TypedDict


class UserProfile(TypedDict):
    name: str
    email: str | None
    roles: list[str]


class Notifier(Protocol):
    def send(self, recipient: str, message: str) -> None: ...


class EmailNotifier:
    def send(self, recipient: str, message: str) -> None:
        print(f"email -> {recipient}: {message}")


def notify_user(user: UserProfile, notifier: Notifier) -> str:
    if user["email"] is None:
        return f"skipped {user['name']} (no email)"
    notifier.send(user["email"], f"roles: {', '.join(user['roles'])}")
    return f"notified {user['name']}"


if __name__ == "__main__":
    alice: UserProfile = {
        "name": "Alice",
        "email": "alice@example.com",
        "roles": ["admin", "editor"],
    }
    print(notify_user(alice, EmailNotifier()))
    print("annotations:", notify_user.__annotations__)
