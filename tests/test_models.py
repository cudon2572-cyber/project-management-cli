import pytest
from models import User, Project, Task


def test_user_creation_and_serialization():
    u = User(name="Amina", email="amina@example.com")
    assert u.name == "Amina"
    data = u.to_dict()
    u2 = User.from_dict(data)
    assert u2.id == u.id
    assert u2.email == "amina@example.com"


def test_user_empty_name_raises():
    with pytest.raises(ValueError):
        User(name="   ")


def test_project_creation_and_serialization():
    p = Project(title="Website", owner_id="u123", due_date="2026-12-31")
    p2 = Project.from_dict(p.to_dict())
    assert p2.title == "Website"
    assert p2.owner_id == "u123"


def test_task_status_and_contributors():
    t = Task(title="Build CLI", project_id="p123")
    assert t.status == "pending"
    t.add_contributor("u1")
    t.add_contributor("u1")
    assert t.contributor_ids == ["u1"]
    t.mark_complete()
    assert t.status == "completed"


def test_task_invalid_status_raises():
    with pytest.raises(ValueError):
        Task(title="Test", project_id="p1", status="unknown") 