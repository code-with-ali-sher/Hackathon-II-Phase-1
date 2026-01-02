# Feature Specification: Advanced Todo Features (Due Dates, Reminders, Recurring Tasks)

**Feature Branch**: `002-advanced-todo-features`
**Created**: 2026-01-02
**Status**: Draft
**Input**: User description: "Create the Advanced Level specification for the Evolution of Todo project. This specification must strictly comply with the global constitution and UPGRADE the already completed Intermediate Level implementation. Scope (Advanced Level - Intelligent Features): - Python-based application - Single user - Existing Intermediate Level features remain unchanged - Adds intelligence through time-based task behavior. Mandatory Foundation: All Intermediate Level features MUST remain fully functional: Task CRUD, Priorities, Tags/Categories, Search, Filter, Sort. Advanced Required Features: 1. Due Dates - Tasks may optionally have a due date - Due date may include both date and time - Tasks without due dates must remain valid - Due dates must be editable. 2. Time-Based Reminders - Tasks with due dates may have reminders - Reminder triggers before the due date/time - Only one reminder per task is required - Reminder configuration is optional. 3. Recurring Tasks - Tasks may be marked as recurring - Supported recurrence patterns: Daily, Weekly, Monthly - When a recurring task is marked complete: A new task instance is automatically created, The due date is rescheduled based on the recurrence rule, Previous task instances must remain unchanged."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Setting Task Due Dates (Priority: P1)

As a user, I want to assign due dates to tasks so that I can track deadlines and prioritize my work.

**Why this priority**: Due dates are the foundation for both reminders and recurring tasks. Without due dates, time-based features cannot function. This is essential for users who need to manage deadlines.

**Independent Test**: Create a task with a due date, verify it displays correctly, edit the due date, and confirm the update persists.

**Acceptance Scenarios**:

1. **Given** a task with no due date, **When** I add a due date (date only), **Then** the task displays the due date and is marked as having a deadline.
2. **Given** a task with no due date, **When** I add a due date with date and time, **Then** the task displays both date and time information.
3. **Given** a task with an existing due date, **When** I edit the due date to a new value, **Then** the task displays the new due date and previous due date is discarded.
4. **Given** a task with a due date, **When** I remove the due date, **Then** the task reverts to having no deadline (null due date).
5. **Given** viewing the task list, **When** tasks have due dates, **Then** tasks display their due dates in a consistent format.

---

### User Story 2 - Receiving Time-Based Reminders (Priority: P1)

As a user, I want to receive reminders before task deadlines so that I can complete important tasks on time.

**Why this priority**: Reminders provide actual user value from due dates. Without reminders, due dates are merely informational. This feature enables proactive task management.

**Independent Test**: Create a task with a due date and reminder, simulate time progression, and verify the reminder triggers appropriately.

**Acceptance Scenarios**:

1. **Given** a task with a due date but no reminder set, **When** I configure a reminder to trigger at a specific time before the due date, **Then** the reminder is saved with the task.
2. **Given** a task with a reminder set, **When** I view the task details, **Then** I can see when the reminder is scheduled.
3. **Given** a task with a reminder that has triggered, **When** I dismiss or acknowledge the reminder, **Then** the reminder is marked as acknowledged (not repeated).
4. **Given** a task with a reminder configured, **When** I modify the task's due date, **Then** the reminder time is adjusted proportionally or invalidated for reconfirmation.
5. **Given** a task without a due date, **When** I attempt to set a reminder, **Then** the system prompts me to set a due date first.

---

### User Story 3 - Managing Recurring Tasks (Priority: P1)

As a user, I want to create tasks that repeat automatically so that I don't have to manually recreate routine tasks.

**Why this priority**: Recurring tasks are a key productivity feature that distinguishes an advanced todo application from basic ones. This reduces user friction for repetitive work.

**Independent Test**: Create a recurring task, mark it complete, verify a new instance is created with the next due date.

**Acceptance Scenarios**:

1. **Given** a task marked as daily recurring, **When** I mark it complete, **Then** a new task instance is created with the due date advanced by 24 hours.
2. **Given** a task marked as weekly recurring, **When** I mark it complete, **Then** a new task instance is created with the due date advanced by 7 days.
3. **Given** a task marked as monthly recurring, **When** I mark it complete, **Then** a new task instance is created with the due date advanced to the same day of the next month.
4. **Given** completing a recurring task, **When** the new instance is created, **Then** all original task attributes (title, description, priority, tags) are copied to the new instance.
5. **Given** completing a recurring task, **When** the new instance is created, **Then** the new instance is NOT marked complete and has no reminder pending.
6. **Given** a non-recurring task, **When** I mark it complete, **Then** it remains complete with no new task created.

---

### User Story 4 - Viewing Tasks with Time-Based Attributes (Priority: P2)

As a user, I want to see tasks sorted and filtered by their due dates and reminder status so that I can focus on what's most urgent.

**Why this priority**: Time-based attributes need visibility for the features to provide value. Users need to quickly identify overdue and upcoming tasks.

**Independent Test**: View task list with time-based attributes visible, filter by due date status (overdue, today, upcoming), sort by due date.

**Acceptance Scenarios**:

1. **Given** viewing the task list, **When** tasks have due dates, **Then** tasks can be sorted by due date (earliest first).
2. **Given** tasks with different due dates, **When** I apply an "overdue" filter, **Then** only tasks past their due date are shown.
3. **Given** tasks with different due dates, **When** I apply a "due today" filter, **Then** only tasks due on the current date are shown.
4. **Given** tasks with reminders, **When** I view task details, **Then** I can see which tasks have pending reminders.
5. **Given** recurring tasks, **When** viewing the task list, **Then** I can identify which tasks are recurring.

---

### User Story 5 - Editing Recurrence Settings (Priority: P2)

As a user, I want to change the recurrence pattern or stop a task from recurring so that I can adapt to changing needs.

**Why this priority**: Users may set up recurring tasks that later need adjustment. This provides flexibility in task management.

**Independent Test**: Change a task's recurrence pattern from daily to weekly, verify new instances follow the new pattern.

**Acceptance Scenarios**:

1. **Given** a recurring task, **When** I change its recurrence pattern, **Then** future instances follow the new pattern.
2. **Given** a recurring task, **When** I disable recurrence, **Then** the task is marked as non-recurring and no new instances are created on completion.
3. **Given** a non-recurring task, **When** I enable recurrence, **Then** the task becomes recurring and creates new instances on completion.
4. **Given** a task with existing recurrence history, **When** I change the pattern, **Then** only future instances are affected.

---

### Edge Cases

- What happens when a due date is in the past?
  - Task should be marked as overdue but still valid
- How does the system handle daylight saving time transitions?
  - Due dates/times should respect local time zone rules
- What happens when completing a recurring task with no due date?
  - New instance is created with null due date
- How does reminder work when due date is in the past?
  - Reminder should trigger immediately if not yet acknowledged
- What happens when monthly recurrence cannot occur (e.g., Feb 30)?
  - System should adjust to last valid day of month
- How are reminders affected when task is deleted?
  - Reminder should be removed with the task

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow tasks to optionally include a due date field (can be null/empty).
- **FR-002**: System MUST support due dates with date only (YYYY-MM-DD) and date with time (YYYY-MM-DD HH:MM).
- **FR-003**: System MUST allow users to add, edit, and remove due dates on any task.
- **FR-004**: System MUST validate that due dates are in a valid format.
- **FR-005**: System MUST allow tasks with due dates to have an optional reminder.
- **FR-006**: System MUST support setting one reminder per task with a configurable trigger time before the due date.
- **FR-007**: System MUST trigger reminders when the current time reaches the reminder time.
- **FR-008**: System MUST allow users to dismiss acknowledged reminders.
- **FR-009**: System MUST mark tasks as overdue when current time passes the due date without completion.
- **FR-010**: System MUST allow tasks to be marked as recurring with a pattern (daily, weekly, monthly).
- **FR-011**: System MUST automatically create a new task instance when a recurring task is marked complete.
- **FR-012**: System MUST calculate the new due date based on the recurrence pattern when creating a new instance.
- **FR-013**: System MUST preserve all task attributes (title, description, priority, tags) when creating a new recurring instance.
- **FR-014**: System MUST NOT create new instances for non-recurring completed tasks.
- **FR-015**: System MUST preserve the original completed task as a historical record.
- **FR-016**: System MUST allow filtering tasks by due date status (overdue, today, upcoming, no date).
- **FR-017**: System MUST allow sorting tasks by due date (earliest first).
- **FR-018**: System MUST preserve all Intermediate Level features unchanged.
- **FR-019**: System MUST display due date and reminder status in task list views.
- **FR-020**: System MUST handle the case when a task with a reminder is deleted (reminder is removed).

### Key Entities

- **Task**: Extended entity with new time-based attributes:
  - `due_date`: Optional datetime for task deadline
  - `reminder_time`: Optional datetime for reminder trigger
  - `reminderAcknowledged`: Boolean flag for reminder status
  - `is_recurring`: Boolean flag for recurrence
  - `recurrence_pattern`: Enum (None, Daily, Weekly, Monthly)
  - `original_task_id`: Reference to parent task (for recurring instances)

- **RecurrenceRule**: Defines how due dates are calculated for recurring tasks:
  - `pattern`: Daily/Weekly/Monthly
  - `interval`: Number of units between repetitions (default 1)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can set a task due date in under 5 seconds.
- **SC-002**: Users can configure a reminder in under 10 seconds.
- **SC-003**: 100% of reminders trigger at the specified time (verified through testing).
- **SC-004**: Recurring task completion creates a new instance within 2 seconds of marking complete.
- **SC-005**: 100% of overdue tasks are correctly identified and displayed.
- **SC-006**: Users can view tasks sorted by due date within 3 seconds.
- **SC-007**: 100% of completed recurring tasks successfully create new instances with correct due dates.
- **SC-008**: All Intermediate Level features (CRUD, priorities, tags, search, filter, sort) remain fully functional.
- **SC-009**: 100% of errors display clear messages to users.

### Scope

#### In Scope

- Due date assignment (add, edit, remove)
- Due date display in task views
- Reminder configuration (set, acknowledge, dismiss)
- Recurring task creation and management
- Recurrence pattern implementation (daily, weekly, monthly)
- Task sorting and filtering by time-based attributes
- Overdue task identification

#### Out of Scope

- Multiple reminders per task (only one supported)
- Complex recurrence patterns (yearly, custom intervals)
- Calendar integration (Google Calendar, Outlook)
- Email or SMS notifications (only in-app reminders)
- Time zone handling beyond local system time
- Task dependencies or prerequisites

### Dependencies

- Intermediate Level specification (001-basic-cli-todo) - All features extend existing task model
- Python datetime module for time calculations
- Local time zone handling

### Assumptions

- Application runs on a system with reliable clock for time-based features
- Users input dates in local time format
- Monthly recurrence uses "same day of month" logic (e.g., Jan 15 -> Feb 15)
- When monthly recurrence day doesn't exist (e.g., Feb 30), system uses last day of month
- Reminder triggers only while application is running (no background service)
- User acknowledges reminders manually in the application
