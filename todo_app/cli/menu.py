"""
CLI Menu for the Todo Console Application.

This module provides the command-line interface for the Phase I implementation.
"""
from typing import Optional
from todo_app.services.task_service import TaskService


class TodoCLI:
    """
    Command-line interface for the Todo application.
    """
    def __init__(self):
        self.task_service = TaskService()

    def display_menu(self):
        """Display the main menu options."""
        print("\n=== Todo Console Application ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Mark Task Incomplete")
        print("7. Exit")
        print("================================")

    def get_user_choice(self) -> str:
        """Get and validate user menu choice."""
        try:
            choice = input("Enter your choice (1-7): ").strip()
            if choice in ['1', '2', '3', '4', '5', '6', '7']:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")
                return self.get_user_choice()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting application...")
            return '7'

    def add_task(self):
        """Handle adding a new task."""
        try:
            description = input("Enter task description: ").strip()
            if not description:
                print("Task description cannot be empty.")
                return

            if len(description) > 1000:
                print("Task description must be less than 1000 characters.")
                return

            task = self.task_service.add_task(description)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def view_tasks(self):
        """Handle viewing all tasks."""
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print("\nYour Tasks:")
        print("-" * 50)
        for task in tasks:
            status = "✓" if task.completed else "○"
            print(f"{status} [{task.id}] {task.description}")
        print("-" * 50)

    def update_task(self):
        """Handle updating a task."""
        try:
            task_id_input = input("Enter task ID to update: ").strip()
            if not task_id_input.isdigit():
                print("Invalid task ID. Please enter a number.")
                return

            task_id = int(task_id_input)
            task = self.task_service.get_task_by_id(task_id)
            if not task:
                print(f"No task found with ID {task_id}.")
                return

            new_description = input(f"Enter new description for task {task_id}: ").strip()
            if not new_description:
                print("Task description cannot be empty.")
                return

            if len(new_description) > 1000:
                print("Task description must be less than 1000 characters.")
                return

            success = self.task_service.update_task(task_id, new_description)
            if success:
                print("Task updated successfully.")
            else:
                print("Failed to update task.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def delete_task(self):
        """Handle deleting a task."""
        try:
            task_id_input = input("Enter task ID to delete: ").strip()
            if not task_id_input.isdigit():
                print("Invalid task ID. Please enter a number.")
                return

            task_id = int(task_id_input)
            task = self.task_service.get_task_by_id(task_id)
            if not task:
                print(f"No task found with ID {task_id}.")
                return

            success = self.task_service.delete_task(task_id)
            if success:
                print("Task deleted successfully.")
            else:
                print("Failed to delete task.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def mark_task_complete(self):
        """Handle marking a task as complete."""
        try:
            task_id_input = input("Enter task ID to mark complete: ").strip()
            if not task_id_input.isdigit():
                print("Invalid task ID. Please enter a number.")
                return

            task_id = int(task_id_input)
            task = self.task_service.get_task_by_id(task_id)
            if not task:
                print(f"No task found with ID {task_id}.")
                return

            success = self.task_service.mark_task_complete(task_id)
            if success:
                print("Task marked as complete.")
            else:
                print("Failed to mark task as complete.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def mark_task_incomplete(self):
        """Handle marking a task as incomplete."""
        try:
            task_id_input = input("Enter task ID to mark incomplete: ").strip()
            if not task_id_input.isdigit():
                print("Invalid task ID. Please enter a number.")
                return

            task_id = int(task_id_input)
            task = self.task_service.get_task_by_id(task_id)
            if not task:
                print(f"No task found with ID {task_id}.")
                return

            success = self.task_service.mark_task_incomplete(task_id)
            if success:
                print("Task marked as incomplete.")
            else:
                print("Failed to mark task as incomplete.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo Console Application!")
        print("Type '7' or 'Exit' to quit the application.")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.view_tasks()
            elif choice == '3':
                self.update_task()
            elif choice == '4':
                self.delete_task()
            elif choice == '5':
                self.mark_task_complete()
            elif choice == '6':
                self.mark_task_incomplete()
            elif choice == '7':
                print("Thank you for using the Todo Console Application. Goodbye!")
                break

            # Pause to let user see the result before showing the menu again
            input("\nPress Enter to continue...")