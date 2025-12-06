from datetime import datetime


class Task:
    def __init__(self, task_id, title, description, created_add):
        self.id = task_id
        self.title = title
        self.description = description
        self.created_at = created_add

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "created_at": self.created_at
        }
