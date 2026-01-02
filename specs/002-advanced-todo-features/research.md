# Research: Advanced Todo Features Technical Decisions

**Feature**: 002-advanced-todo-features
**Created**: 2026-01-02
**Status**: Complete

## Research Questions

### Q1: How to store optional date/time values?

**Options**:
- `Optional[datetime]` - Full datetime with timezone awareness
- `Optional[date]` - Date only, no time component
- Separate `Optional[date]` and `Optional[time]` fields

**Decision**: Use `Optional[datetime]` for due dates. Python's `datetime` can represent:
- Date only: `datetime(year, month, day, 0, 0, 0)` - midnight of that date
- Date + time: Full datetime value

This simplifies storage (single field) and comparison operations. Timezone awareness: use `datetime.now(timezone.utc)` for consistency.

### Q2: How to represent recurrence patterns?

**Options**:
- String enum: `"daily"`, `"weekly"`, `"monthly"`
- Python Enum class
- Integer constants

**Decision**: Python Enum (`RecurrencePattern.DAILY`, `WEEKLY`, `MONTHLY`, `NONE`). Benefits:
- Type safety (can't accidentally set invalid value)
- IDE autocomplete support
- Self-documenting code

### Q3: How to trigger reminders without background workers?

**Options**:
- Check reminders on every user interaction
- Time-based check on task display/list operations
- Dedicated "check reminders" CLI option

**Decision**: Three-pronged approach:
1. Check reminders on every task list display (implicit)
2. Dedicated "check reminders" menu option (explicit)
3. No automatic background triggering - user must interact with CLI

This aligns with the constraint: "Reminder triggers only while application is running (no background service)."

### Q4: How to handle monthly recurrence edge cases (e.g., Jan 31 -> Feb)?

**Options**:
- Error/skip that occurrence
- Move to Feb 28 (last valid day)
- Move to Mar 3 (same weekday after)

**Decision**: Move to last valid day of month (e.g., Jan 31 -> Feb 28). This is:
- Predictable behavior
- Matches common calendar app behavior
- Spec requirement: "System should adjust to last valid day of month"

### Q5: How to preserve history of completed recurring tasks?

**Options**:
- Keep all instances in main task list (current design)
- Separate "completed" archive list
- Add `original_task_id` reference chain

**Decision**: Keep all instances in main list with `original_task_id` for reference. Benefits:
- Existing list/t/sort/filter code works unchanged
- Users can see history by filtering on `original_task_id` or searching by title
- No data duplication or sync issues

### Q6: How to calculate next due date for recurring tasks?

**Options**:
- Store computed next_due_date field
- Calculate on-the-fly from original_due_date + pattern
- Store last_completed_date + pattern

**Decision**: Calculate on-the-fly. Formula:
- Daily: `current_due_date + timedelta(days=1)`
- Weekly: `current_due_date + timedelta(weeks=1)`
- Monthly: Calculate same day next month, handle edge cases

This avoids data drift and keeps one source of truth.

## Technical References

- Python `datetime` module documentation
- Python `dataclasses` field options (default_factory)
- `dataclasses.field(default_factory=list)` for mutable defaults

## Assumptions Validated

1. Single-user, in-memory storage - no concurrency concerns
2. Application exits when CLI closes - no state persistence needed
3. Local timezone handling - use system local time for display
4. No external calendar integration required
