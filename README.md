# Project Management CLI Tool

A Python command-line tool for managing users, projects, and tasks with local JSON persistence and rich terminal output.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install rich python-dateutil pytest
```

## Usage
```bash
# Users
python main.py add-user --name "Amina" --email "amina@example.com"
python main.py list-users

# Projects
python main.py add-project --user "Amina" --title "Website Redesign" --due "2026-12-31"
python main.py list-projects

# Tasks
python main.py add-task --project "Website Redesign" --title "Build homepage" --due "2026-12-25"
python main.py complete-task --task "Build homepage"
python main.py list-tasks
```

## Running Tests
```bash
pytest -v
``` 