"""
Integration tests for the CLI functionality.
"""
from io import StringIO
from unittest.mock import patch
from todo_app.cli.menu import TodoCLI


class TestTodoCLI:
    """Tests for the TodoCLI class."""

    def test_add_and_view_task(self):
        """Test adding a task and then viewing it."""
        cli = TodoCLI()

        # Add a task
        cli.task_service.add_task("Test task")

        # Verify the task exists
        tasks = cli.task_service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].description == "Test task"

    def test_update_task(self):
        """Test updating a task."""
        cli = TodoCLI()

        # Add a task
        task = cli.task_service.add_task("Original task")
        task_id = task.id

        # Update the task
        success = cli.task_service.update_task(task_id, "Updated task")
        assert success is True

        # Verify the update
        updated_task = cli.task_service.get_task_by_id(task_id)
        assert updated_task is not None
        assert updated_task.description == "Updated task"

    def test_delete_task(self):
        """Test deleting a task."""
        cli = TodoCLI()

        # Add a task
        task = cli.task_service.add_task("Test task")
        task_id = task.id

        # Verify it exists
        tasks = cli.task_service.get_all_tasks()
        assert len(tasks) == 1

        # Delete the task
        success = cli.task_service.delete_task(task_id)
        assert success is True

        # Verify it's gone
        tasks = cli.task_service.get_all_tasks()
        assert len(tasks) == 0

    def test_mark_task_complete(self):
        """Test marking a task as complete."""
        cli = TodoCLI()

        # Add a task
        task = cli.task_service.add_task("Test task")
        task_id = task.id
        assert task.completed is False

        # Mark as complete
        success = cli.task_service.mark_task_complete(task_id)
        assert success is True

        # Verify the status changed
        updated_task = cli.task_service.get_task_by_id(task_id)
        assert updated_task is not None
        assert updated_task.completed is True

    def test_mark_task_incomplete(self):
        """Test marking a task as incomplete."""
        cli = TodoCLI()

        # Add a task and mark as complete
        task = cli.task_service.add_task("Test task")
        task_id = task.id
        cli.task_service.mark_task_complete(task_id)
        updated_task = cli.task_service.get_task_by_id(task_id)
        assert updated_task is not None
        assert updated_task.completed is True

        # Mark as incomplete
        success = cli.task_service.mark_task_incomplete(task_id)
        assert success is True

        # Verify the status changed
        updated_task = cli.task_service.get_task_by_id(task_id)
        assert updated_task is not None
        assert updated_task.completed is False