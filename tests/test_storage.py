from models import User, Project, Task
from utils import Storage


def test_storage_save_and_load(tmp_path):
    db_file = tmp_path / "test_db.json"
    storage = Storage(db_file)

    user = User(name="Ali", email="ali@example.com")
    project = Project(title="CLI Tool", owner_id=user.id)
    task = Task(title="Write Tests", project_id=project.id, contributor_ids=[user.id])

    storage.save({"users": [user], "projects": [project], "tasks": [task]})
    loaded = storage.load()

    assert len(loaded["users"]) == 1
    assert loaded["users"][0].name == "Ali"
    assert loaded["projects"][0].title == "CLI Tool"
    assert loaded["tasks"][0].title == "Write Tests" 