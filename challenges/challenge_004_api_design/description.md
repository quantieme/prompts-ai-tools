# Challenge 004: REST API for Task Management

## Task
Design and implement a RESTful API for a task management system with proper error handling, validation, and status codes.

## Requirements
- Implement a TaskManager class with CRUD operations
- Support filtering by status and priority
- Include proper input validation
- Return appropriate HTTP-like status codes
- Handle edge cases gracefully

## Features to Implement
1. Create task (with title, description, priority)
2. Get task by ID
3. List all tasks with optional filters
4. Update task status
5. Delete task
6. Validate all inputs

## Data Model
```python
Task:
- id: int (auto-increment)
- title: str (required, 1-100 chars)
- description: str (optional, max 500 chars)
- status: str (todo/in_progress/done)
- priority: int (1-5)
- created_at: datetime
```

## Constraints
- Thread-safe operations
- Efficient lookups (O(1) for get by ID)
- Memory efficient
