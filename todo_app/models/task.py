"""
Task model for the Todo Console Application.

This module defines the Task data model and in-memory storage structure
for the Phase I implementation.
"""
from typing import List, Dict, Optional
from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a single todo task with ID, description, and completion status.
    """
    id: int
    description: str
    completed: bool = False

    def __post_init__(self):
        """Validate task attributes after initialization."""
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("Task ID must be a positive integer")

        if not isinstance(self.description, str) or not self.description.strip():
            raise ValueError("Task description must be a non-empty string")

        if not isinstance(self.completed, bool):
            raise ValueError("Task completion status must be a boolean")


class InMemoryTaskStorage:
    """
    In-memory storage for tasks using a list and a counter for ID generation.
    """
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, description: str) -> Task:
        """Add a new task with the given description."""
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty or whitespace only")

        if len(description) > 1000:
            raise ValueError("Task description must be less than 1000 characters")

        task = Task(id=self._next_id, description=description.strip())
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID, or None if not found."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks."""
        return self._tasks.copy()

    def update_task(self, task_id: int, new_description: str) -> bool:
        """Update a task's description. Returns True if successful."""
        if not new_description or not new_description.strip():
            raise ValueError("Task description cannot be empty or whitespace only")

        if len(new_description) > 1000:
            raise ValueError("Task description must be less than 1000 characters")

        for task in self._tasks:
            if task.id == task_id:
                task.description = new_description.strip()
                return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID. Returns True if successful."""
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def mark_task_complete(self, task_id: int) -> bool:
        """Mark a task as complete. Returns True if successful."""
        for task in self._tasks:
            if task.id == task_id:
                task.completed = True
                return True
        return False

    def mark_task_incomplete(self, task_id: int) -> bool:
        """Mark a task as incomplete. Returns True if successful."""
        for task in self._tasks:
            if task.id == task_id:
                task.completed = False
                return True
        return False