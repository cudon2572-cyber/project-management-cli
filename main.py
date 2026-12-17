import argparse
from models import User, Project, Task
from utils import Storage, parse_due_date, print_success, print_error, print_table

storage = Storage()


def find_by_id_or_name(items, key, attr="name"):
    for item in items:
        if item.id == key or getattr(item, attr, "").lower() == key.lower():
            return item
    return None


def main():
    parser = argparse.ArgumentParser(description="Python Project Management CLI Tool")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # User commands
    p_add_user = subparsers.add_parser("add-user", help="Add a new user")
    p_add_user.add_argument("--name", required=True, help="User name")
    p_add_user.add_argument("--email", default="", help="User email")

    subparsers.add_parser("list-users", help="List all users")

    # Project commands
    p_add_proj = subparsers.add_parser("add-project", help="Add a new project")
    p_add_proj.add_argument("--user", required=True, help="Owner user ID or name")
    p_add_proj.add_argument("--title", required=True, help="Project title")
    p_add_proj.add_argument("--desc", default="", help="Project description")
    p_add_proj.add_argument("--due", default=None, help="Due date (YYYY-MM-DD)")

    subparsers.add_parser("list-projects", help="List all projects")

    # Task commands
    p_add_task = subparsers.add_parser("add-task", help="Add a task to a project")
    p_add_task.add_argument("--project", required=True, help="Project ID or title")
    p_add_task.add_argument("--title", required=True, help="Task title")
    p_add_task.add_argument("--due", default=None, help="Due date (YYYY-MM-DD)")

    p_complete = subparsers.add_parser("complete-task", help="Mark a task as completed")
    p_complete.add_argument("--task", required=True, help="Task ID or title")

    subparsers.add_parser("list-tasks", help="List all tasks")

    args = parser.parse_args()
    data = storage.load()

    try:
        if args.command == "add-user":
            user = User(name=args.name, email=args.email)
            data["users"].append(user)
            storage.save(data)
            print_success(f"Added user '{user.name}' (ID: {user.id})")

        elif args.command == "list-users":
            rows = [[u.id, u.name, u.email, u.created_at] for u in data["users"]]
            print_table("Users", ["ID", "Name", "Email", "Created At"], rows)

        elif args.command == "add-project":
            user = find_by_id_or_name(data["users"], args.user, "name")
            if not user:
                print_error(f"User '{args.user}' not found.")
                return
            due = parse_due_date(args.due)
            proj = Project(title=args.title, owner_id=user.id, description=args.desc, due_date=due)
            data["projects"].append(proj)
            storage.save(data)
            print_success(f"Added project '{proj.title}' (ID: {proj.id}) for {user.name}")

        elif args.command == "list-projects":
            rows = [
                [p.id, p.title, p.owner_id, p.due_date or "-", p.created_at]
                for p in data["projects"]
            ]
            print_table("Projects", ["ID", "Title", "Owner ID", "Due Date", "Created At"], rows)

        elif args.command == "add-task":
            proj = find_by_id_or_name(data["projects"], args.project, "title")
            if not proj:
                print_error(f"Project '{args.project}' not found.")
                return
            due = parse_due_date(args.due)
            task = Task(title=args.title, project_id=proj.id, due_date=due)
            data["tasks"].append(task)
            storage.save(data)
            print_success(f"Added task '{task.title}' (ID: {task.id}) to '{proj.title}'")

        elif args.command == "complete-task":
            task = find_by_id_or_name(data["tasks"], args.task, "title")
            if not task:
                print_error(f"Task '{args.task}' not found.")
                return
            task.mark_complete()
            storage.save(data)
            print_success(f"Marked task '{task.title}' as completed.")

        elif args.command == "list-tasks":
            rows = [
                [t.id, t.title, t.project_id, t.status, t.due_date or "-"]
                for t in data["tasks"]
            ]
            print_table("Tasks", ["ID", "Title", "Project ID", "Status", "Due Date"], rows)

    except ValueError as e:
        print_error(str(e))


if __name__ == "__main__":
    main() 