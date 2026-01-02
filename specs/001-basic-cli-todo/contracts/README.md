# Contracts: Basic CLI Todo (Phase I)

**Note**: API contracts are not applicable for Phase I.

This is a console CLI application with no external API endpoints, REST services, or GraphQL interfaces. All interactions occur via direct user input through the console.

## CLI Interface Contract (Informal)

The "contract" for Phase I is the menu-driven user interface:

### Menu Options

| Option | Action | User Input | Output |
|--------|--------|-------------|--------|
| 1 | Add Task | Task title (1-200 chars) | Confirmation or error message |
| 2 | View Task List | None | List of tasks or "No tasks found" |
| 3 | Mark Task Complete | Task ID (integer) | Confirmation or error message |
| 4 | Mark Task Incomplete | Task ID (integer) | Confirmation or error message |
| 5 | Update Task | Task ID, new title (1-200 chars) | Confirmation or error message |
| 6 | Delete Task | Task ID (integer) | Confirmation or error message |
| 7 | Exit | None | Application terminates |

### Input Validation Contract

- **Task ID**: Must parse as integer and exist in task list
- **Task Title**: Must be 1-200 characters, not empty/whitespace-only
- **Menu Option**: Must be integer in range [1, 7]

### Error Message Contract

All error messages are clear, actionable, and user-friendly:
- Empty/whitespace title: "Error: Task title cannot be empty"
- Title too long: "Error: Task title must be 200 characters or less"
- Invalid ID format: "Error: Please enter a valid number"
- Task not found: "Error: Task not found"
- Empty list action: "Error: No tasks found"
- Invalid menu option: "Error: Invalid option, please try again"

### Confirmation Message Contract

All successful operations display a confirmation:
- Add Task: "Task added successfully"
- Update Task: "Task updated successfully"
- Delete Task: "Task deleted successfully"
- Mark Complete: "Task marked as complete"
- Mark Incomplete: "Task marked as incomplete"

## Future Contracts

Later phases with web APIs (Phase III+) will include formal contracts:
- OpenAPI/Swagger specifications
- REST endpoint definitions
- Request/response schemas
- Error codes and payloads

Phase I intentionally excludes these to maintain simplicity and focus on console interface.
