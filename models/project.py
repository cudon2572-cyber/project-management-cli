import uuid
from datetime import datetime


class Project:
    """Represents a project owned by a user."""

    def __init__(
        self,
        title: str,
        owner_id: str,
        description: str = "",
        due_date: str | None = None,
        project_id: str | None = None,
        created_at: str | None = None,
    ):
        if not title or not title.strip():
            raise ValueError("Project title cannot be empty.")
        self.id = project_id or uuid.uuid4().hex[:8]
        self.title = title.strip()
        self.owner_id = owner_id
        self.description = description.strip()
        self.due_date = due_date
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "owner_id": self.owner_id,
            "description": self.description,
            "due_date": self.due_date,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Project":
        return cls(
            title=data["title"],
            owner_id=data["owner_id"],
            description=data.get("description", ""),
            due_date=data.get("due_date"),
            project_id=data.get("id"),
            created_at=data.get("created_at"),
        ) 