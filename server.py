
from mcp.server import MCPServer

from database import (
    init_db,
    create_task,
    get_tasks,
    mark_task_completed
)

# Create MCP server
mcp = MCPServer("Task Manager MCP")


# TOOL 1: Add a task
@mcp.tool()
def add_task(title: str, description: str = "") -> str:
    """Add a new task to the task manager."""

    task_id = create_task(title, description)

    return f"Task added successfully! Task ID: {task_id}"


# TOOL 2: List all tasks
@mcp.tool()
def list_tasks() -> str:
    """Retrieve all tasks from the task manager."""

    tasks = get_tasks()

    if not tasks:
        return "No tasks found."

    result = []

    for task in tasks:
        result.append(
            f"ID: {task['id']} | "
            f"Title: {task['title']} | "
            f"Description: {task['description']} | "
            f"Status: {task['status']}"
        )

    return "\n".join(result)


# TOOL 3: Complete a task
@mcp.tool()
def complete_task(task_id: int) -> str:
    """Mark a task as completed using its ID."""

    updated = mark_task_completed(task_id)

    if updated == 0:
        return f"Task with ID {task_id} was not found."

    return f"Task {task_id} marked as completed!"


@mcp.resource("tasks://all", mime_type="application/json")
def get_all_tasks() -> list[dict]:
    """Read all tasks stored in the Task Manager database."""
    return get_tasks()

@mcp.prompt()
def task_summary():
    return "You are a task management assistant. Summarize the user's tasks, identify pending tasks, and suggest priorities."

# Initialize database
init_db()


# Start MCP server
if __name__ == "__main__":
    mcp.run()
