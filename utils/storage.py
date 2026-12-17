import json
from pathlib import Path
from models import User, Project, Task

DEFAULT_DATA_FILE = Path("data/db.json")


class Storage:
    """Handles loading and saving Users, Projects, and Tasks to a JSON file."""

    def __init__(self, filepath: str | Path = DEFAULT_DATA_FILE):
        self.filepath = Path(filepath)
        self.filepath.parent.mkdir(parents=True, exist_ok=True)

    def load(self) -> dict[str, list]:
        empty = {"users": [], "projects": [], "tasks": []}
        if not self.filepath.exists():
            return empty
        try:
            with self.filepath.open("r", encoding="utf-8") as f:
                raw = json.load(f)
        except (json.JSONDecodeError, OSError):
            return empty
        if not isinstance(raw, dict):
            return empty

        return {
            "users": [User.from_dict(u) for u in raw.get("users", [])],
            "projects": [Project.from_dict(p) for p in raw.get("projects", [])],
            "tasks": [Task.from_dict(t) for t in raw.get("tasks", [])],
        }

    def save(self, data: dict[str, list]) -> None:
        serialized = {
            "users": [u.to_dict() for u in data.get("users", [])],
            "projects": [p.to_dict() for p in data.get("projects", [])],
            "tasks": [t.to_dict() for t in data.get("tasks", [])],
        }
        with self.filepath.open("w", encoding="utf-8") as f:
            json.dump(serialized, f, indent=2) 