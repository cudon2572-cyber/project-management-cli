import uuid
from datetime import datetime


class User:
    """Represents a user in the project management system."""

    def __init__(
        self,
        name: str,
        email: str = "",
        user_id: str | None = None,
        created_at: str | None = None,
    ):
        if not name or not name.strip():
            raise ValueError("User name cannot be empty.")
        self.id = user_id or uuid.uuid4().hex[:8]
        self.name = name.strip()
        self.email = email.strip()
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "User":
        return cls(
            name=data["name"],
            email=data.get("email", ""),
            user_id=data.get("id"),
            created_at=data.get("created_at"),
        ) 