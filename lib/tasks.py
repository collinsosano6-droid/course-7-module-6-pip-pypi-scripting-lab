"""Classes that model users and their tasks."""


class Task:
    """A single to-do item."""

    def __init__(self, title, completed=False):
        self.title = title
        self.completed = completed

    def complete(self):
        """Mark this task as done."""
        self.completed = True


class User:
    """A user who owns a list of tasks."""

    def __init__(self, name):
        self.name = name
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def find_task(self, title):
        """Return the first unfinished task with this title, or None."""
        for task in self.tasks:
            if task.title == title and not task.completed:
                return task
        return None