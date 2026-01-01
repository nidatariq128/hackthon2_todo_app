"""
Unit tests for the TaskService class.
"""
import pytest
from todo_app.services.task_service import TaskService


class TestTaskService:
    """Tests for the TaskService class."""

    def setup_method(self):
        """Set up a fresh TaskService instance for each test."""
        self.service = TaskService()

    def test_initial_state(self):
        """Test initial state of the service."""
        tasks = self.service.get_all_tasks()
        assert len(tasks) == 0

    def test_add_task(self):
        """Test adding a task."""
        task = self.service.add_task("Test task")

        assert task.id == 1
        assert task.description == "Test task"
        assert task.completed is False

        # Verify the task is stored
        tasks = self.service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == 1

    def test_add_task_with_empty_description(self):
        """Test adding a task with an empty description."""
        with pytest.raises(ValueError):
            self.service.add_task("")

    def test_add_task_with_whitespace_description(self):
        """Test adding a task with a whitespace-only description."""
        with pytest.raises(ValueError):
            self.service.add_task("   ")

    def test_add_task_with_long_description(self):
        """Test adding a task with a long description."""
        long_desc = "A" * 1000
        task = self.service.add_task(long_desc)

        assert task.description == long_desc

    def test_add_task_with_too_long_description(self):
        """Test adding a task with a description that's too long."""
        long_desc = "A" * 1001  # More than 1000 characters

        with pytest.raises(ValueError):
            self.service.add_task(long_desc)

    def test_get_all_tasks(self):
        """Test getting all tasks."""
        # Add some tasks
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")

        tasks = self.service.get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0].id == task1.id
        assert tasks[1].id == task2.id

    def test_get_task_by_id(self):
        """Test getting a task by ID."""
        task = self.service.add_task("Test task")

        retrieved_task = self.service.get_task_by_id(task.id)
        assert retrieved_task is not None
        assert retrieved_task.id == task.id
        assert retrieved_task.description == task.description

    def test_get_task_by_id_not_found(self):
        """Test getting a task by ID that doesn't exist."""
        self.service.add_task("Test task")

        retrieved_task = self.service.get_task_by_id(999)
        assert retrieved_task is None

    def test_update_task(self):
        """Test updating a task."""
        task = self.service.add_task("Original task")

        success = self.service.update_task(task.id, "Updated task")
        assert success is True

        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.description == "Updated task"

    def test_update_task_not_found(self):
        """Test updating a task that doesn't exist."""
        self.service.add_task("Test task")

        success = self.service.update_task(999, "Updated task")
        assert success is False

    def test_update_task_with_empty_description(self):
        """Test updating a task with an empty description."""
        task = self.service.add_task("Test task")

        with pytest.raises(ValueError):
            self.service.update_task(task.id, "")

    def test_update_task_with_whitespace_description(self):
        """Test updating a task with a whitespace-only description."""
        task = self.service.add_task("Test task")

        with pytest.raises(ValueError):
            self.service.update_task(task.id, "   ")

    def test_delete_task(self):
        """Test deleting a task."""
        task = self.service.add_task("Test task")

        success = self.service.delete_task(task.id)
        assert success is True

        tasks = self.service.get_all_tasks()
        assert len(tasks) == 0

    def test_delete_task_not_found(self):
        """Test deleting a task that doesn't exist."""
        self.service.add_task("Test task")

        success = self.service.delete_task(999)
        assert success is False

    def test_mark_task_complete(self):
        """Test marking a task as complete."""
        task = self.service.add_task("Test task")
        assert task.completed is False

        success = self.service.mark_task_complete(task.id)
        assert success is True

        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.completed is True

    def test_mark_task_complete_not_found(self):
        """Test marking a task as complete that doesn't exist."""
        self.service.add_task("Test task")

        success = self.service.mark_task_complete(999)
        assert success is False

    def test_mark_task_incomplete(self):
        """Test marking a task as incomplete."""
        task = self.service.add_task("Test task")
        # First mark as complete
        self.service.mark_task_complete(task.id)
        assert task.completed is True

        success = self.service.mark_task_incomplete(task.id)
        assert success is True

        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.completed is False

    def test_mark_task_incomplete_not_found(self):
        """Test marking a task as incomplete that doesn't exist."""
        self.service.add_task("Test task")

        success = self.service.mark_task_incomplete(999)
        assert success is False