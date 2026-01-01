# CLI Contract: Phase I Todo Console Application

## Task Management Operations

### Add Task
- **Command**: User selects option 1 from main menu
- **Input**: Task description string
- **Success Response**: Confirmation message with assigned task ID
- **Error Response**: Error message for invalid input

### View Tasks
- **Command**: User selects option 2 from main menu
- **Input**: None
- **Success Response**: Formatted list of all tasks with IDs, descriptions, and completion status
- **Error Response**: Message if no tasks exist

### Update Task
- **Command**: User selects option 3 from main menu
- **Input**: Task ID (integer) and new description string
- **Success Response**: Confirmation message of update
- **Error Response**: Error message for invalid ID or description

### Delete Task
- **Command**: User selects option 4 from main menu
- **Input**: Task ID (integer)
- **Success Response**: Confirmation message of deletion
- **Error Response**: Error message for invalid ID

### Mark Task Complete
- **Command**: User selects option 5 from main menu
- **Input**: Task ID (integer)
- **Success Response**: Confirmation message of status change
- **Error Response**: Error message for invalid ID

### Mark Task Incomplete
- **Command**: User selects option 6 from main menu
- **Input**: Task ID (integer)
- **Success Response**: Confirmation message of status change
- **Error Response**: Error message for invalid ID

## Input Validation
- Task IDs must be positive integers corresponding to existing tasks
- Task descriptions must not be empty or contain only whitespace
- Task descriptions must be less than 1000 characters

## Error Handling
- All error responses provide clear, user-friendly messages
- Invalid operations do not affect the task list
- Application continues running after error conditions