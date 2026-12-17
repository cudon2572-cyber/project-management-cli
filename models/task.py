import uuid
from datetime import datetime

VALID_STATUSES = {"pending", "in_progress", "completed"}


class Task:
    """Represents a task belonging to a project."""

    def __init__(
        self,
        title: str,
        project_id: str,
        due_date: str | None = None,
        status: str = "pending",
        contributor_ids: list[str] | None = None,
        task_id: str | None = None,
        created_at: str | None = None,
    ):
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty.")
        if status not in VALID_STATUSES:
            raise ValueError(
                f"Invalid status '{status}'. Must be one of {sorted(VALID_STATUSES)}."
            )
        self.id = task_id or uuid.uuid4().hex[:8]
        self.title = title.strip()
        self.project_id = project_id
        self.due_date = due_date
        self.status = status
        self.contributor_ids = list(dict.fromkeys(contributor_ids or []))
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def add_contributor(self, user_id: str) -> None:
        if user_id not in self.contributor_ids:
            self.contributor_ids.append(user_id)

    def mark_complete(self) -> None:
        self.status = "completed"

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "project_id": self.project_id,
            "due_date": self.due_date,
            "status": self.status,
            "contributor_ids": self.contributor_ids,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        return cls(
            title=data["title"],
            project_id=data["project_id"],
            due_date=data.get("due_date"),
            status=data.get("status", "pending"),
            contributor_ids=data.get("contributor_ids", []),
            task_id=data.get("id"),
            created_at=data.get("created_at"),
        ) 