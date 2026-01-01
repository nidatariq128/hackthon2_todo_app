"""
Unit tests for the Task model and InMemoryTaskStorage.
"""
import pytest
from todo_app.models.task import Task, InMemoryTaskStorage


class TestTask:
    """Tests for the Task dataclass."""

    def test_task_creation_valid(self):
        """Test creating a valid task."""
        task = Task(id=1, description="Test task", completed=False)
        assert task.id == 1
        assert task.description == "Test task"
        assert task.completed is False

    def test_task_creation_completed(self):
        """Test creating a completed task."""
        task = Task(id=1, description="Test task", completed=True)
        assert task.id == 1
        assert task.description == "Test task"
        assert task.completed is True

    def test_task_id_validation(self):
        """Test validation of task ID."""
        with pytest.raises(ValueError):
            Task(id=0, description="Test task")

        with pytest.raises(ValueError):
            Task(id=-1, description="Test task")

    def test_task_description_validation(self):
        """Test validation of task description."""
        with pytest.raises(ValueError):
            Task(id=1, description="")

        with pytest.raises(ValueError):
            Task(id=1, description="   ")

        with pytest.raises(ValueError):
            Task(id=1, description=123)  # type: ignore

    def test_task_completed_validation(self):
        """Test validation of task completed status."""
        with pytest.raises(ValueError):
            Task(id=1, description="Test task", completed="true")  # type: ignore


class TestInMemoryTaskStorage:
    """Tests for the InMemoryTaskStorage class."""

    def test_initial_state(self):
        """Test initial state of storage."""
        storage = InMemoryTaskStorage()
        assert len(storage.get_all_tasks()) == 0
        assert storage._next_id == 1

    def test_add_task(self):
        """Test adding a task."""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Test task")

        assert task.id == 1
        assert task.description == "Test task"
        assert task.completed is False
        assert len(storage.get_all_tasks()) == 1

    def test_add_task_with_long_description(self):
        """Test adding a task with a long description."""
        storage = InMemoryTaskStorage()
        long_desc = "A" * 1000
        task = storage.add_task(long_desc)

        assert task.description == long_desc

    def test_add_task_with_too_long_description(self):
        """Test adding a task with a description that's too long."""
        storage = InMemoryTaskStorage()
        long_desc = "A" * 1001  # More than 1000 characters

        with pytest.raises(ValueError):
            storage.add_task(long_desc)

    def test_get_task_by_id(self):
        """Test getting a task by ID."""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Test task")

        retrieved_task = storage.get_task_by_id(task.id)
        assert retrieved_task is not None
        assert retrieved_task.id == task.id
        assert retrieved_task.description == task.description

    def test_get_task_by_id_not_found(self):
        """Test getting a task by ID that doesn't exist."""
        storage = InMemoryTaskStorage()
        storage.add_task("Test task")

        retrieved_task = storage.get_task_by_id(999)
        assert retrieved_task is None

    def test_get_all_tasks(self):
        """Test getting all tasks."""
        storage = InMemoryTaskStorage()
        task1 = storage.add_task("Task 1")
        task2 = storage.add_task("Task 2")

        tasks = storage.get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0].id == task1.id
        assert tasks[1].id == task2.id

    def test_update_task(self):
        """Test updating a task."""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Original task")

        success = storage.update_task(task.id, "Updated task")
        assert success is True

        updated_task = storage.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.description == "Updated task"

    def test_update_task_not_found(self):
        """Test updating a task that doesn't exist."""
        storage = InMemoryTaskStorage()
        storage.add_task("Test task")

        success = storage.update_task(999, "Updated task")
        assert success is False

    def test_update_task_with_empty_description(self):
        """Test updating a task with an empty description."""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Test task")

        with pytest.raises(ValueError):
            storage.update_task(task.id, "")

    def test_delete_task(self):
        """Test deleting a task."""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Test task")

        success = storage.delete_task(task.id)
        assert success is True
        assert len(storage.get_all_tasks()) == 0

    def test_delete_task_not_found(self):
        """Test deleting a task that doesn't exist."""
        storage = InMemoryTaskStorage()
        storage.add_task("Test task")

        success = storage.delete_task(999)
        assert success is False

    def test_mark_task_complete(self):
        """Test marking a task as complete."""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Test task")
        assert task.completed is False

        success = storage.mark_task_complete(task.id)
        assert success is True

        updated_task = storage.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.completed is True

    def test_mark_task_complete_not_found(self):
        """Test marking a task as complete that doesn't exist."""
        storage = InMemoryTaskStorage()
        storage.add_task("Test task")

        success = storage.mark_task_complete(999)
        assert success is False

    def test_mark_task_incomplete(self):
        """Test marking a task as incomplete."""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Test task")
        # First mark as complete
        storage.mark_task_complete(task.id)
        assert task.completed is True

        success = storage.mark_task_incomplete(task.id)
        assert success is True

        updated_task = storage.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.completed is False

    def test_mark_task_incomplete_not_found(self):
        """Test marking a task as incomplete that doesn't exist."""
        storage = InMemoryTaskStorage()
        storage.add_task("Test task")

        success = storage.mark_task_incomplete(999)
        assert success is False