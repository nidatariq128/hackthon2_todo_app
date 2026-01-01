# Quickstart Guide: Phase I Todo Console Application

## Prerequisites
- Python 3.8 or higher installed on your system

## Running the Application

1. Navigate to the project directory:
   ```bash
   cd todo_app
   ```

2. Run the main application:
   ```bash
   python main.py
   ```

## Using the Application

When the application starts, you'll see a menu with the following options:

1. **Add Task**: Enter a task description to add a new task to your list
2. **View Tasks**: Display all tasks with their completion status
3. **Update Task**: Modify the description of an existing task by ID
4. **Delete Task**: Remove a task from your list by ID
5. **Mark Complete**: Mark a task as complete by ID
6. **Mark Incomplete**: Mark a completed task as incomplete by ID
7. **Exit**: Quit the application

### Example Workflow
1. Select "Add Task" and enter "Buy groceries" when prompted
2. Select "View Tasks" to see your task list
3. Select "Mark Complete" and enter the task ID to mark it as complete
4. Select "View Tasks" again to see the updated status
5. Select "Exit" when finished

## Error Handling
- If you enter an invalid task ID, the application will show an error message
- If you try to perform operations on an empty task list, you'll receive an appropriate message
- Invalid inputs will be rejected with helpful error messages

## Stopping the Application
The application will continue running until you select "Exit" from the menu. All tasks will be lost when you exit as this is an in-memory application.