class Task:
    """Represents a single task in the system."""
    def __init__(self, title, description, completed=False):
        self.title = title
        self.description = description
        self.completed = completed

    def mark_completed(self):
        self.completed = True

    def to_dict(self):
        """Converts task object to a dictionary for storage."""
        return {
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data):
        """Creates a task object from a dictionary."""
        return cls(data["title"], data["description"], data["completed"])

    def __str__(self):
        status = "[X]" if self.completed else "[ ]"
        return f"{status} {self.title}: {self.description}"
