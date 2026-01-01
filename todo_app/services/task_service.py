"""
Task Service for the Todo Console Application.

This module provides business logic for task management operations
based on the Phase I specification.
"""
from typing import List, Optional
from todo_app.models.task import InMemoryTaskStorage, Task


class TaskService:
    """
    Service class that handles business logic for task operations.
    """
    def __init__(self):
        self.storage = InMemoryTaskStorage()

    def add_task(self, description: str) -> Task:
        """
        Add a new task with the given description.

        Args:
            description: The task description

        Returns:
            The created Task object

        Raises:
            ValueError: If description is invalid
        """
        # Validate the description according to requirements
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty or whitespace only")

        if len(description) > 1000:
            raise ValueError("Task description must be less than 1000 characters")

        # Add the task using the storage layer
        return self.storage.add_task(description)

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.

        Returns:
            List of all Task objects
        """
        return self.storage.get_all_tasks()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object if found, None otherwise
        """
        return self.storage.get_task_by_id(task_id)

    def update_task(self, task_id: int, new_description: str) -> bool:
        """
        Update a task's description.

        Args:
            task_id: The ID of the task to update
            new_description: The new description for the task

        Returns:
            True if the task was updated, False if not found

        Raises:
            ValueError: If new_description is invalid
        """
        return self.storage.update_task(task_id, new_description)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if not found
        """
        return self.storage.delete_task(task_id)

    def mark_task_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id: The ID of the task to mark complete

        Returns:
            True if the task was marked complete, False if not found
        """
        return self.storage.mark_task_complete(task_id)

    def mark_task_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark incomplete

        Returns:
            True if the task was marked incomplete, False if not found
        """
        return self.storage.mark_task_incomplete(task_id)