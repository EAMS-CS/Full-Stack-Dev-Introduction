database = [
    {"id": 1, "title": "Learn what an API is", "done": False},
    {"id": 2, "title": "Try a Git branch", "done": True},
]

def get_tasks():
    """Backend: return tasks without exposing the stored dictionaries."""
    return [task.copy() for task in database]

def add_task(title):
    """Backend: validate input and save a new task in the database."""
    clean_title = title.strip()
    if not clean_title:
        raise ValueError("A task title cannot be empty.")

    task = {"id": len(database) + 1, "title": clean_title, "done": False}
    database.append(task)
    return task.copy()

def show_tasks(tasks):
    """Frontend: display task data for a user."""
    for task in tasks:
        status = "done" if task["done"] else "not done"
        print(f'{task["id"]}. {task["title"]} ({status})')

if __name__ == "__main__":
    print("Frontend asks the backend for tasks:")
    show_tasks(get_tasks())

    print("\nFrontend submits a new task:")
    add_task("Review the full-stack glossary")
    show_tasks(get_tasks())