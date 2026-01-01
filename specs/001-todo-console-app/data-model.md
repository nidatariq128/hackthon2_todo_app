# Data Model: Phase I Todo Console Application

## Task Entity

### Fields
- **id**: Integer, unique, auto-incrementing, required
  - Generated sequentially starting from 1
  - Used as the primary identifier for operations
- **description**: String, required, non-empty
  - Text description of the task
  - Minimum length: 1 character
- **completed**: Boolean, required
  - Indicates whether the task is completed
  - Default value: False

### Validation Rules
- Task ID must be a positive integer
- Task description must not be empty or contain only whitespace
- Task description must be less than 1000 characters to prevent excessive input
- Task completion status must be a boolean value

### State Transitions
- New task: `completed = False` (default)
- Mark complete: `completed = True`
- Mark incomplete: `completed = False`

## In-Memory Storage Structure

### Task Collection
- **Type**: List of Task objects/dictionaries
- **Access**: Sequential integer index for direct access
- **Operations**: Add, retrieve by ID, update, delete

### ID Generation Strategy
- **Start**: 1
- **Increment**: +1 for each new task
- **Management**: Track next available ID with a counter variable

## Relationships
- No relationships needed as this is a single-user, single-list application