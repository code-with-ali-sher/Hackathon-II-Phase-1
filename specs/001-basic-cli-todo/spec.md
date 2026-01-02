# Feature Specification: Basic CLI Todo (Phase I - Intermediate Level)

**Feature Branch**: `001-basic-cli-todo`
**Created**: 2025-12-31
**Status**: Draft
**Input**: Create the Phase I (Intermediate Level) specification for the "Evolution of Todo" project. This Phase I specification defines the Intermediate Level behavior of the Todo application. Features include: Core Task Management (Add, View, Update, Delete, Mark Complete/Incomplete), Task Priorities (High, Medium, Low with Medium default), Task Categories/Tags (optional, free-form), Search Tasks (by keyword in title, description, tags), Filter Tasks (by status, priority, tag), and Sort Tasks (alphabetical, priority, creation order).

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add Task with Priority and Tags (Priority: P1)

User creates a new task by providing a task title, optional description, priority level, and optional tags. The task is stored temporarily and appears in the task list.

**Why this priority**: Core foundation - users cannot use a todo system without the ability to create tasks. This is the fundamental value proposition.

**Independent Test**: Can be tested by running the application, selecting "Add Task", entering task details (title, optional description, priority, optional tags), and verifying the task was added by checking the task count or listing tasks.

**Acceptance Scenarios**:

1. **Given** the application is running with an empty task list, **When** user selects "Add Task", enters a valid task title, **Then** the task is added with Medium priority, no description, no tags, and a confirmation message is displayed
2. **Given** the application has existing tasks, **When** user selects "Add Task", enters a valid task title and priority, **Then** the new task is appended to the list with the next sequential ID
3. **Given** user selects "Add Task", **When** user enters an empty or whitespace-only task title, **Then** the system displays an error message and does not create a task
4. **Given** user selects "Add Task", **When** user enters a task title longer than 200 characters, **Then** the system displays an error message and does not create a task
5. **Given** user selects "Add Task", **When** user enters a valid priority value (High, Medium, Low), **Then** the task is created with the specified priority
6. **Given** user selects "Add Task", **When** user enters an invalid priority value, **Then** the system displays an error message and the task is not created
7. **Given** user selects "Add Task", **When** user optionally enters a description (1-500 characters), **Then** the task is created with the provided description
8. **Given** user selects "Add Task", **When** user optionally enters one or more tags (comma-separated), **Then** the task is created with the specified tags
9. **Given** user selects "Add Task", **When** user does not provide tags, **Then** the task is created with zero tags

---

### User Story 2 - View Task List (Priority: P1)

User views all currently tracked tasks in a list format showing task ID, completion status, priority, title, and tags. This enables users to review what they need to accomplish.

**Why this priority**: Essential for utility - users must be able to see their tasks to act on them. Without viewing, the todo system has no practical value.

**Independent Test**: Can be tested by running the application, adding multiple tasks with different priorities and tags, selecting "View Task List", and verifying all tasks are displayed with correct information.

**Acceptance Scenarios**:

1. **Given** the application has multiple tasks (some complete, some incomplete, various priorities), **When** user selects "View Task List", **Then** all tasks are displayed with ID, status, priority, title, and tags in a readable format
2. **Given** the application has no tasks, **When** user selects "View Task List", **Then** a "No tasks found" message is displayed
3. **Given** the application has tasks, **When** user selects "View Task List", **Then** tasks are displayed in the current sort order (default: creation order, oldest to newest)
4. **Given** the application has tasks with tags, **When** user selects "View Task List", **Then** tags are displayed as a comma-separated list for each task
5. **Given** the application has tasks with descriptions, **When** user selects "View Task List", **Then** descriptions are shown (possibly truncated if too long)

---

### User Story 3 - Mark Task Complete/Incomplete (Priority: P1)

User toggles the completion status of a specific task by providing its ID. This enables tracking progress on tasks.

**Why this priority**: Core productivity feature - users need to mark tasks as done to feel accomplishment and manage what remains. Without completion tracking, the system is just a list, not a todo list.

**Independent Test**: Can be tested by adding tasks, marking a task as complete, viewing the list to verify the status changed, and then marking it incomplete again.

**Acceptance Scenarios**:

1. **Given** the application has incomplete tasks, **When** user selects "Mark Task Complete", enters a valid task ID, **Then** the task status changes to complete and a confirmation message is displayed
2. **Given** the application has complete tasks, **When** user selects "Mark Task Incomplete", enters a valid task ID, **Then** the task status changes to incomplete and a confirmation message is displayed
3. **Given** the application has tasks, **When** user enters an invalid task ID (non-existent or non-numeric), **Then** the system displays an error message and no status change occurs
4. **Given** the application has no tasks, **When** user attempts to mark a task complete or incomplete, **Then** the system displays an error message indicating no tasks exist

---

### User Story 4 - Update Task (Priority: P2)

User modifies an existing task's title, description, priority, or tags by providing its ID. This enables correcting mistakes or refining task details.

**Why this priority**: Important for usability - users make mistakes or change their mind. Without updates, the only option is to delete and recreate, which loses completion status and creation order.

**Independent Test**: Can be tested by adding a task, selecting "Update Task", entering its ID and new details, then viewing the list to verify the changes.

**Acceptance Scenarios**:

1. **Given** the application has tasks, **When** user selects "Update Task", enters a valid task ID and a valid new title, **Then** the task title is updated and a confirmation message is displayed
2. **Given** the application has tasks, **When** user selects "Update Task", enters a valid task ID and an empty or whitespace-only title, **Then** the system displays an error message and the task remains unchanged
3. **Given** the application has tasks, **When** user selects "Update Task", enters a valid task ID and a title longer than 200 characters, **Then** the system displays an error message and the task remains unchanged
4. **Given** the application has tasks, **When** user selects "Update Task", enters a valid task ID and a new priority (High, Medium, Low), **Then** the task priority is updated
5. **Given** the application has tasks, **When** user selects "Update Task", enters a valid task ID and an invalid priority value, **Then** the system displays an error message and the task remains unchanged
6. **Given** the application has tasks, **When** user selects "Update Task", enters a valid task ID and new tags, **Then** the task tags are replaced with the new tags
7. **Given** the application has tasks, **When** user selects "Update Task", enters a valid task ID and a new description, **Then** the task description is updated
8. **Given** the application has tasks, **When** user enters an invalid task ID (non-existent or non-numeric), **Then** the system displays an error message and no update occurs
9. **Given** the application has no tasks, **When** user attempts to update a task, **Then** the system displays an error message indicating no tasks exist

---

### User Story 5 - Delete Task (Priority: P2)

User removes a task from the list by providing its ID. This enables removing completed or no-longer-needed tasks to maintain a clean list.

**Why this priority**: Essential for list maintenance - users need to remove irrelevant tasks. Without deletion, the list grows indefinitely with completed tasks, reducing utility.

**Independent Test**: Can be tested by adding tasks, selecting "Delete Task", entering a valid task ID, then viewing the list to verify the task was removed.

**Acceptance Scenarios**:

1. **Given** the application has tasks, **When** user selects "Delete Task", enters a valid task ID, **Then** the task is removed from the list and a confirmation message is displayed
2. **Given** the application has tasks, **When** user enters an invalid task ID (non-existent or non-numeric), **Then** the system displays an error message and no deletion occurs
3. **Given** the application has multiple tasks, **When** user deletes a task, **Then** remaining task IDs are NOT renumbered (original IDs persist)
4. **Given** the application has no tasks, **When** user attempts to delete a task, **Then** the system displays an error message indicating no tasks exist

---

### User Story 6 - Search Tasks (Priority: P2)

User searches for tasks by keyword, which matches against task title, description, and tags. This enables finding specific tasks quickly.

**Why this priority**: Important for usability - as the task list grows, users need to find specific tasks without scrolling through the entire list.

**Independent Test**: Can be tested by adding tasks with various titles, descriptions, and tags, then searching for keywords and verifying only matching tasks are displayed.

**Acceptance Scenarios**:

1. **Given** the application has tasks with various titles, descriptions, and tags, **When** user selects "Search Tasks" and enters a keyword that matches a task title, **Then** all tasks with matching titles are displayed
2. **Given** the application has tasks, **When** user selects "Search Tasks" and enters a keyword that matches a task description, **Then** all tasks with matching descriptions are displayed
3. **Given** the application has tasks with tags, **When** user selects "Search Tasks" and enters a keyword that matches a task tag, **Then** all tasks with matching tags are displayed
4. **Given** the application has tasks, **When** user selects "Search Tasks" and enters a keyword that matches multiple fields across multiple tasks, **Then** all matching tasks are displayed
5. **Given** the application has tasks, **When** user selects "Search Tasks" and enters a keyword that matches nothing, **Then** a "No tasks found" message is displayed
6. **Given** the application has no tasks, **When** user attempts to search, **Then** the system displays an error message indicating no tasks exist
7. **Given** the application has tasks, **When** user selects "Search Tasks" and enters an empty or whitespace-only keyword, **Then** the system displays an error message

---

### User Story 7 - Filter Tasks (Priority: P2)

User filters the task list by a single criterion: completion status, priority, or tag. This enables focusing on specific subsets of tasks.

**Why this priority**: Important for organization - users need to focus on incomplete tasks, high-priority tasks, or tasks in specific categories.

**Independent Test**: Can be tested by adding tasks with various statuses, priorities, and tags, then applying filters and verifying only matching tasks are displayed.

**Acceptance Scenarios**:

1. **Given** the application has tasks with various completion statuses, **When** user selects "Filter Tasks", chooses "By Status", and selects "Incomplete", **Then** only incomplete tasks are displayed
2. **Given** the application has tasks with various completion statuses, **When** user selects "Filter Tasks", chooses "By Status", and selects "Complete", **Then** only complete tasks are displayed
3. **Given** the application has tasks with various priorities, **When** user selects "Filter Tasks", chooses "By Priority", and selects "High", **Then** only high-priority tasks are displayed
4. **Given** the application has tasks with various priorities, **When** user selects "Filter Tasks", chooses "By Priority", and selects "Medium", **Then** only medium-priority tasks are displayed
5. **Given** the application has tasks with various priorities, **When** user selects "Filter Tasks", chooses "By Priority", and selects "Low", **Then** only low-priority tasks are displayed
6. **Given** the application has tasks with tags, **When** user selects "Filter Tasks", chooses "By Tag", and enters a tag name, **Then** only tasks with that tag are displayed
7. **Given** the application has tasks, **When** user selects "Filter Tasks", chooses "By Tag", and enters a tag that no task has, **Then** a "No tasks found" message is displayed
8. **Given** the application has no tasks, **When** user attempts to filter, **Then** the system displays an error message indicating no tasks exist
9. **Given** the application has tasks, **When** user clears the filter, **Then** all tasks are displayed again

---

### User Story 8 - Sort Tasks (Priority: P3)

User changes the display order of the task list by choosing a sort criterion: alphabetical (by title), priority level, or creation order. This enables organizing tasks according to user preference.

**Why this priority**: Nice-to-have for organization - sorting helps users focus on what matters most to them.

**Independent Test**: Can be tested by adding tasks with various titles and priorities, changing sort options, and verifying tasks appear in the correct order.

**Acceptance Scenarios**:

1. **Given** the application has tasks, **When** user selects "Sort Tasks" and chooses "Alphabetical", **Then** tasks are displayed in ascending alphabetical order by title
2. **Given** the application has tasks, **When** user selects "Sort Tasks" and chooses "Priority", **Then** tasks are displayed with High priority first, then Medium, then Low (within each priority, creation order is maintained)
3. **Given** the application has tasks, **When** user selects "Sort Tasks" and chooses "Creation Order", **Then** tasks are displayed in order of creation (oldest first) - this is the default
4. **Given** the application has tasks sorted by a criterion other than creation order, **When** user changes to a different sort criterion, **Then** the display order updates to reflect the new criterion
5. **Given** the application has no tasks, **When** user attempts to sort, **Then** a "No tasks found" message is displayed
6. **Given** the application has tasks, **When** user exits the application and restarts, **Then** sorting resets to the default (creation order)

---

### Edge Cases

- **Invalid Task ID**: When user enters a non-existent task ID for update/delete/mark-complete operations, the system displays "Task not found" error message and prompts for valid input
- **Invalid Priority Value**: When user enters a priority value other than High, Medium, or Low, the system displays an error message listing valid options
- **Empty Task List**: When user attempts any operation that requires tasks (view, update, delete, mark-complete, search, filter, sort) on an empty list, the system displays "No tasks found" message
- **No Search Results**: When search returns no matches, the system displays "No tasks found matching '[keyword]'" message
- **No Filter Results**: When filter returns no matches, the system displays "No tasks found matching filter" message
- **Tasks Without Tags**: Tasks without tags display with an empty or placeholder tag field (e.g., "No tags" or blank)
- **Multiple Tags on Single Task**: Tags are displayed as a comma-separated list (e.g., "work, home, urgent")
- **Non-numeric Input for Task ID**: System displays an error message and prompts for valid numeric input
- **Title Character Limits**: System rejects titles shorter than 1 character or longer than 200 characters
- **Description Character Limits**: If description exceeds 500 characters, system rejects it or truncates (to be determined during planning)
- **Case Sensitivity**: Search is case-insensitive; filters by tag are case-insensitive; sort is case-insensitive for titles

---

## Requirements *(mandatory)*

### Functional Requirements

#### Core Task Management
- **FR-001**: System MUST allow users to add tasks with a title (1-200 characters, required)
- **FR-002**: System MUST allow users to optionally provide a task description (0-500 characters, optional)
- **FR-003**: System MUST allow users to view all tasks in a list format
- **FR-004**: System MUST allow users to mark tasks as complete or incomplete by ID
- **FR-005**: System MUST allow users to update an existing task's title, description, priority, or tags
- **FR-006**: System MUST allow users to delete tasks from the list by ID
- **FR-007**: System MUST reject empty or whitespace-only task titles
- **FR-008**: System MUST reject task titles longer than 200 characters
- **FR-009**: System MUST display clear error messages for invalid operations
- **FR-010**: System MUST display confirmation messages for successful operations
- **FR-011**: System MUST assign a sequential numeric ID to each task (starting from 1)
- **FR-012**: System MUST NOT reuse deleted task IDs
- **FR-013**: System MUST track completion status for each task (complete/incomplete)
- **FR-014**: System MUST display task list in the current sort order

#### Task Priorities
- **FR-015**: System MUST assign a priority level to each task (High, Medium, or Low)
- **FR-016**: System MUST default new tasks to Medium priority when no priority is specified
- **FR-017**: System MUST accept only valid priority values (High, Medium, Low, case-insensitive)
- **FR-018**: System MUST reject invalid priority values with an error message
- **FR-019**: System MUST allow users to update the priority of existing tasks

#### Task Tags
- **FR-020**: System MUST allow zero or more tags on each task
- **FR-021**: System MUST accept tags as free-form strings (alphanumeric, spaces, punctuation)
- **FR-022**: System MUST treat tags as optional (no tags allowed)
- **FR-023**: System MUST display all tags associated with a task
- **FR-024**: System MUST allow users to add, replace, or remove tags via update
- **FR-025**: System MUST support comma-separated tag input during task creation and update

#### Search Tasks
- **FR-026**: System MUST allow users to search tasks by keyword
- **FR-027**: System MUST search across task title, description, and tags
- **FR-028**: System MUST perform case-insensitive search
- **FR-029**: System MUST display all tasks matching the search keyword
- **FR-030**: System MUST display "No tasks found" message when no matches exist
- **FR-031**: System MUST reject empty or whitespace-only search keywords

#### Filter Tasks
- **FR-032**: System MUST allow users to filter tasks by completion status (complete/incomplete)
- **FR-033**: System MUST allow users to filter tasks by priority (High/Medium/Low)
- **FR-034**: System MUST allow users to filter tasks by tag (exact match, case-insensitive)
- **FR-035**: System MUST support only single-filter operations at a time
- **FR-036**: System MUST display all tasks matching the filter criterion
- **FR-037**: System MUST display "No tasks found" message when filter returns no results
- **FR-038**: System MUST provide a way to clear the current filter and show all tasks

#### Sort Tasks
- **FR-039**: System MUST allow users to sort tasks alphabetically by title (A-Z)
- **FR-040**: System MUST allow users to sort tasks by priority level (High > Medium > Low)
- **FR-041**: System MUST allow users to sort tasks by creation order (oldest first) - default
- **FR-042**: System MUST maintain stable sort within equal values (creation order for same priority, alphabetical for same title)
- **FR-043**: System MUST apply sorting to display only; stored task order remains creation-based
- **FR-044**: System MUST reset sort to default (creation order) when the application restarts

#### System Behavior
- **FR-045**: System MUST store all data in memory only (no files, no databases)
- **FR-046**: System MUST lose all data when the application terminates
- **FR-047**: System MUST support a menu-driven console interface
- **FR-048**: System MUST display numbered menu options for each action
- **FR-049**: System MUST return to the main menu after completing any action
- **FR-050**: System MUST allow users to exit the application via a menu option
- **FR-051**: System MUST validate task IDs before attempting update/delete/complete operations

### Key Entities

- **Task**: Represents a single todo item. Key attributes:
  - **ID**: Unique integer, sequential starting from 1, never reused
  - **Title**: String, 1-200 characters, required
  - **Description**: String, 0-500 characters, optional
  - **Priority**: Enum (High, Medium, Low), defaults to Medium
  - **Tags**: List of strings, zero or more items, each tag is 1-50 characters
  - **Status**: Enum (Complete, Incomplete), defaults to Incomplete
  - **CreatedTimestamp**: Date/time of task creation (used for creation order sort)

---

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a new task with priority and tags in under 15 seconds from the main menu
- **SC-002**: Users can view the complete task list in under 5 seconds (for up to 100 tasks)
- **SC-003**: Users can mark a task as complete or incomplete in under 10 seconds
- **SC-004**: Users can update a task (title, priority, tags, or description) in under 15 seconds
- **SC-005**: Users can delete a task in under 10 seconds
- **SC-006**: Users can find a specific task using search in under 10 seconds
- **SC-007**: Users can filter the task list in under 5 seconds
- **SC-008**: Users can change the sort order in under 3 seconds
- **SC-009**: 100% of error cases display clear, actionable error messages
- **SC-010**: 100% of successful operations display confirmation messages
- **SC-011**: Users can complete the full cycle (add with priority/tags, view, complete, update, search, delete) for a task in under 90 seconds
- **SC-012**: Search returns correct results with 100% accuracy (all and only matching tasks)
- **SC-013**: Filter returns correct results with 100% accuracy (all and only matching tasks)
- **SC-014**: Sort order displays correctly according to selected criterion

---

## Assumptions

- User is familiar with basic command-line interface concepts (selecting numbered options)
- User understands that all data is temporary and will be lost when the application closes
- Single-threaded execution is acceptable (no concurrent users)
- Keyboard input is sufficient for all interactions (no mouse or advanced input methods)
- Standard console/terminal is available with UTF-8 character support
- Application runs in an interactive session where the user stays at the keyboard
- Tags are comma-separated when entering multiple tags
- Priority values are entered as text (High, Medium, Low) not numbers
- Search is substring-based (keyword can appear anywhere in title/description/tag)
- Filter by tag requires exact tag match (case-insensitive)

---

## Scope (Inclusions and Exclusions)

### Inclusions

- Menu-driven console interface
- CRUD operations for tasks (Create, Read, Update, Delete)
- Task status tracking (complete/incomplete)
- Task priority levels (High, Medium, Low) with default Medium
- Task tags (optional, multiple per task)
- Task descriptions (optional)
- Task search by keyword (title, description, tags)
- Task filter by single criterion (status, priority, or tag)
- Task sort by criterion (alphabetical, priority, creation order)
- Validation for task inputs (title, description, priority, tags, IDs)
- Error and confirmation messages
- Sequential task IDs

### Exclusions

- Persistent storage (files, databases)
- Multiple task lists or workspaces
- Multi-user support
- Authentication or authorization
- Configuration options or user settings
- Export or import functionality
- Undo/redo capabilities
- Recurring tasks
- Task due dates or deadlines
- Web or API interfaces
- Graphical user interface
- Background jobs or scheduled tasks
- Task dependencies or subtasks
- Collaborative features (sharing, assigning tasks)
- Notifications or reminders
- Drag-and-drop task reordering
- Bulk operations (bulk delete, bulk complete)
- Pagination for large task lists
- Color-coded terminal output
- Export to file formats (CSV, JSON, etc.)
