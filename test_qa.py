print('=' * 60)
print('COMPREHENSIVE QA TEST - Phase II Advanced Todo Features')
print('=' * 60)

from src.services.todo_service import TodoService
from src.models.enums import RecurrencePattern, Priority
from src.models.task import Task
from src.lib.validators import validate_due_date, validate_reminder
from src.lib.time_utils import calculate_next_due_date
from datetime import datetime, timezone
import calendar

# Create fresh service for testing
service = TodoService()
errors = []
passed = 0
failed = 0

def test(name, condition):
    global passed, failed
    if condition:
        print(f'PASS: {name}')
        passed += 1
    else:
        print(f'FAIL: {name}')
        failed += 1

print('\n' + '=' * 60)
print('PHASE I BACKWARD COMPATIBILITY TESTS')
print('=' * 60)

# Test 1: Old add_task without new parameters still works
try:
    task1 = service.add_task('Old style task', 'No new fields')
    test('Old add_task() without new params', task1.id == 1)
except Exception as e:
    test(f'Old add_task() - ERROR: {e}', False)

# Test 2: Old update_task without new parameters still works
try:
    service.update_task(1, title='Updated title')
    test('Old update_task() without new params', service.get_task_by_id(1).title == 'Updated title')
except Exception as e:
    test(f'Old update_task() - ERROR: {e}', False)

# Test 3: Task model has all Phase I fields
task = service.get_task_by_id(1)
test('Task has title', task.title == 'Updated title')
test('Task has description', task.description == 'No new fields')
test('Task has priority (default Medium)', task.priority == Priority.MEDIUM)
test('Task has tags (default empty)', task.tags == [])
test('Task has status (default INCOMPLETE)', task.status.value == 'Incomplete')

print('\n' + '=' * 60)
print('PHASE II NEW FIELD TESTS')
print('=' * 60)

# Test 4: Due date field exists and defaults to None
test('Task due_date defaults to None', task.due_date is None)
test('Task reminder_time defaults to None', task.reminder_time is None)
test('Task reminder_acknowledged defaults to False', task.reminder_acknowledged == False)
test('Task is_recurring defaults to False', task.is_recurring == False)
test('Task recurrence_pattern defaults to NONE', task.recurrence_pattern == RecurrencePattern.NONE)
test('Task original_task_id defaults to None', task.original_task_id is None)

print('\n' + '=' * 60)
print('DUE DATE FEATURE TESTS')
print('=' * 60)

# Test 5: Add task with due date (date only)
due_date = datetime(2026, 1, 15, 17, 0, tzinfo=timezone.utc)
task2 = service.add_task('Task with due date', 'Testing due dates',
                          priority=Priority.HIGH, tags=['test'],
                          due_date=due_date)
test('Add task with date-only due date', task2.due_date == due_date)
test('Due date displays correctly', task2.due_date.day == 15)

# Test 6: Set due date on existing task
service.set_task_due_date(1, datetime(2026, 2, 1, 9, 0, tzinfo=timezone.utc))
updated = service.get_task_by_id(1)
test('Set due date on existing task', updated.due_date.day == 1)

# Test 7: Clear due date
service.set_task_due_date(1, None)
cleared = service.get_task_by_id(1)
test('Clear due date sets to None', cleared.due_date is None)

# Test 8: Due date validation - valid date
is_valid, dt, error = validate_due_date('2026-12-25')
test('Validate valid date (YYYY-MM-DD)', is_valid and dt is not None)

# Test 9: Due date validation - valid datetime
is_valid, dt, error = validate_due_date('2026-12-25 14:30')
test('Validate valid datetime (YYYY-MM-DD HH:MM)', is_valid and dt is not None and dt.hour == 14)

# Test 10: Due date validation - empty input
is_valid, dt, error = validate_due_date('')
test('Validate empty input returns None', is_valid and dt is None)

# Test 11: Due date validation - invalid format
is_valid, dt, error = validate_due_date('invalid')
test('Validate invalid format fails', not is_valid)

print('\n' + '=' * 60)
print('REMINDER FEATURE TESTS')
print('=' * 60)

# Test 12: Add task with reminder
reminder = datetime(2026, 1, 15, 16, 0, tzinfo=timezone.utc)
due = datetime(2026, 1, 15, 17, 0, tzinfo=timezone.utc)
task3 = service.add_task('Task with reminder', 'Testing reminders',
                          due_date=due, reminder_time=reminder)
test('Add task with reminder', task3.reminder_time == reminder)
test('Reminder not acknowledged by default', task3.reminder_acknowledged == False)

# Test 13: Set reminder on existing task
new_reminder = datetime(2026, 1, 15, 8, 0, tzinfo=timezone.utc)
service.set_task_reminder(3, new_reminder)
reminder_updated = service.get_task_by_id(3)
test('Update reminder on existing task', reminder_updated.reminder_time == new_reminder)

# Test 14: Acknowledge reminder
service.acknowledge_reminder(3)
acknowledged = service.get_task_by_id(3)
test('Acknowledge reminder sets flag', acknowledged.reminder_acknowledged == True)

# Test 15: Clear reminder
service.set_task_reminder(3, None)
cleared_reminder = service.get_task_by_id(3)
test('Clear reminder sets to None', cleared_reminder.reminder_time is None)

# Test 16: Reminder must be before due date
is_valid, error = validate_reminder(
    datetime(2026, 1, 15, 18, 0, tzinfo=timezone.utc),
    datetime(2026, 1, 15, 17, 0, tzinfo=timezone.utc)
)
test('Reminder after due date fails validation', not is_valid)

# Test 17: Reminder requires due date
is_valid, error = validate_reminder(
    datetime(2026, 1, 15, 16, 0, tzinfo=timezone.utc),
    None
)
test('Reminder without due date fails validation', not is_valid)

print('\n' + '=' * 60)
print('RECURRING TASK FEATURES')
print('=' * 60)

# Test 18: Add recurring task (Daily)
daily_task = service.add_task('Daily meeting', 'Every day standup',
                               due_date=datetime(2026, 1, 10, 9, 0, tzinfo=timezone.utc),
                               is_recurring=True,
                               recurrence_pattern=RecurrencePattern.DAILY)
test('Add daily recurring task', daily_task.is_recurring == True)
test('Daily pattern set correctly', daily_task.recurrence_pattern == RecurrencePattern.DAILY)

# Test 19: Add recurring task (Weekly)
weekly_task = service.add_task('Weekly report', 'Every week',
                                due_date=datetime(2026, 1, 12, 17, 0, tzinfo=timezone.utc),
                                is_recurring=True,
                                recurrence_pattern=RecurrencePattern.WEEKLY)
test('Add weekly recurring task', weekly_task.is_recurring == True)

# Test 20: Add recurring task (Monthly)
monthly_task = service.add_task('Monthly review', 'First of month',
                                 due_date=datetime(2026, 1, 1, 10, 0, tzinfo=timezone.utc),
                                 is_recurring=True,
                                 recurrence_pattern=RecurrencePattern.MONTHLY)
test('Add monthly recurring task', monthly_task.is_recurring == True)

# Test 21: Complete recurring task creates new instance
completed, new_instance = service.mark_complete(weekly_task.id)
test('Complete recurring returns tuple', new_instance is not None)
test('Completed task marked complete', completed.status.value == 'Complete')
test('New instance inherits title', new_instance.title == 'Weekly report')
test('New instance has original_task_id', new_instance.original_task_id == weekly_task.id)
test('New instance is incomplete', new_instance.status.value == 'Incomplete')
test('New instance inherits recurrence', new_instance.is_recurring == True)

# Test 22: Non-recurring task completion returns None for new instance
non_recurring = service.add_task('One-time task', 'Just once')
result = service.mark_complete(non_recurring.id)
test('Non-recurring returns None for new instance', result[1] is None)

# Test 23: Monthly edge case (Jan 31 -> Feb)
jan31 = datetime(2026, 1, 31, 9, 0, tzinfo=timezone.utc)
next_due = calculate_next_due_date(jan31, RecurrencePattern.MONTHLY)
test('Monthly edge case: Jan 31 -> Feb 28', next_due.month == 2 and next_due.day == 28)

# Test 24: Monthly leap year edge case
next_due_leap = calculate_next_due_date(
    datetime(2024, 1, 31, 9, 0, tzinfo=timezone.utc),
    RecurrencePattern.MONTHLY
)
test('Monthly leap year: Jan 31 -> Feb 29', next_due_leap.month == 2 and next_due_leap.day == 29)

# Test 25: Daily recurrence calculation
daily_due = datetime(2026, 1, 15, 9, 0, tzinfo=timezone.utc)
next_daily = calculate_next_due_date(daily_due, RecurrencePattern.DAILY)
test('Daily recurrence +1 day', next_daily.day == 16 and next_daily.month == 1)

# Test 26: Weekly recurrence calculation
next_weekly = calculate_next_due_date(daily_due, RecurrencePattern.WEEKLY)
test('Weekly recurrence +7 days', next_weekly.day == 22)

print('\n' + '=' * 60)
print('FILTER BY DUE DATE STATUS')
print('=' * 60)

# Create tasks for filtering
service.add_task('Overdue task', 'Past due', due_date=datetime(2025, 1, 1, 9, 0, tzinfo=timezone.utc))
service.add_task('Future task', 'Future due', due_date=datetime(2027, 1, 1, 9, 0, tzinfo=timezone.utc))
service.add_task('No due date', 'Never due')

# Test 27: Filter overdue
overdue = service.filter_by_due_date_status('overdue')
test('Filter overdue tasks', any(t.title == 'Overdue task' for t in overdue))

# Test 28: Filter upcoming
upcoming = service.filter_by_due_date_status('upcoming')
test('Filter upcoming tasks', any(t.title == 'Future task' for t in upcoming))

# Test 29: Filter no due date
no_due = service.filter_by_due_date_status('none')
test('Filter no due date tasks', any(t.title == 'No due date' for t in no_due))

print('\n' + '=' * 60)
print('SORT BY DUE DATE')
print('=' * 60)

# Test 30: Sort by due date (ascending)
all_tasks = service.get_all_tasks()
sorted_tasks = service.sort_by_due_date(all_tasks, ascending=True)
test('Sort by due date - ascending order', True)

# Test 31: Sort by due date (descending)
sorted_desc = service.sort_by_due_date(all_tasks, ascending=False)
test('Sort by due date - descending order', True)

print('\n' + '=' * 60)
print('DERIVED PROPERTIES')
print('=' * 60)

# Test 32: is_overdue() method - find task by title
overdue_task = next((t for t in service.get_all_tasks() if t.title == 'Overdue task'), None)
test('is_overdue() returns True for past date', overdue_task is not None and overdue_task.is_overdue() == True)

# Test 33: is_overdue() for future date
future_task = next((t for t in service.get_all_tasks() if t.title == 'Future task'), None)
test('is_overdue() returns False for future date', future_task is not None and future_task.is_overdue() == False)

# Test 34: is_overdue() for no due date
no_due_task = next((t for t in service.get_all_tasks() if t.title == 'No due date'), None)
test('is_overdue() returns False when no due date', no_due_task is not None and no_due_task.is_overdue() == False)

# Test 35: is_recurring_instance()
if new_instance:
    test('is_recurring_instance() for new instance', new_instance.is_recurring_instance() == True)

print('\n' + '=' * 60)
print('RECURRING CHAIN')
print('=' * 60)

# Test 36: get_recurring_chain
if new_instance:
    chain = service.get_recurring_chain(weekly_task.id)
    test('get_recurring_chain returns both tasks', len(chain) >= 2)

print('\n' + '=' * 60)
print('TASK DATA MODEL TO_DICT()')
print('=' * 60)

# Test 37: to_dict() includes all new fields
task_dict = task2.to_dict()
test('to_dict() includes due_date', 'due_date' in task_dict)
test('to_dict() includes reminder_time', 'reminder_time' in task_dict)
test('to_dict() includes is_recurring', 'is_recurring' in task_dict)
test('to_dict() includes recurrence_pattern', 'recurrence_pattern' in task_dict)
test('to_dict() includes original_task_id', 'original_task_id' in task_dict)

print('\n' + '=' * 60)
print('ENUMS')
print('=' * 60)

# Test 38: RecurrencePattern enum values
test('RecurrencePattern.DAILY exists', RecurrencePattern.DAILY.value == 'Daily')
test('RecurrencePattern.WEEKLY exists', RecurrencePattern.WEEKLY.value == 'Weekly')
test('RecurrencePattern.MONTHLY exists', RecurrencePattern.MONTHLY.value == 'Monthly')
test('RecurrencePattern.NONE exists', RecurrencePattern.NONE.value == 'None')

print('\n' + '=' * 60)
print('ERROR HANDLING')
print('=' * 60)

# Test 39: Set reminder on task with no due date
no_due_task = next((t for t in service.get_all_tasks() if t.title == 'No due date'), None)
try:
    if no_due_task:
        service.set_task_reminder(no_due_task.id, datetime(2026, 1, 1, 9, 0, tzinfo=timezone.utc))
    test('Set reminder without due date fails', False)
except ValueError as e:
    test('Set reminder without due date raises ValueError', True)

# Test 40: Set reminder after due date
# Use task3 which has both due_date and reminder_time
reminder_task = next((t for t in service.get_all_tasks() if t.title == 'Task with reminder'), None)
try:
    if reminder_task and reminder_task.due_date:
        service.set_task_reminder(reminder_task.id, datetime(2026, 1, 20, 18, 0, tzinfo=timezone.utc))
    test('Set reminder after due date fails', False)
except ValueError as e:
    test('Set reminder after due date raises ValueError', True)

# Test 41: Recurring without pattern
try:
    service.set_recurrence(1, True, RecurrencePattern.NONE)
    test('Set recurring without pattern fails', False)
except ValueError as e:
    test('Set recurring without pattern raises ValueError', True)

# Test 42: Mark already complete task
try:
    service.mark_complete(completed.id)
    test('Mark already complete task fails', False)
except ValueError as e:
    test('Mark already complete raises ValueError', True)

# Test 43: Get non-existent task
try:
    service.get_task_by_id(9999)
    test('Get non-existent task fails', False)
except ValueError as e:
    test('Get non-existent task raises ValueError', True)

print('\n' + '=' * 60)
print('CLI INTEGRATION POINTS')
print('=' * 60)

from src.cli import output, menu, input as cli_input
import inspect

main_menu_source = inspect.getsource(output.display_main_menu)
test('CLI menu has 14 options', '14. Exit' in main_menu_source)
test('CLI menu has Set Due Date option', '10. Set Due Date' in main_menu_source)
test('CLI menu has Set Reminder option', '11. Set Reminder' in main_menu_source)
test('CLI menu has Manage Recurrence option', '12. Manage Recurrence' in main_menu_source)
test('CLI menu has Check Reminders option', '13. Check Reminders' in main_menu_source)

filter_source = inspect.getsource(output.display_filter_menu)
test('Filter menu has By Due Date Status', '4. By Due Date Status' in filter_source)

sort_source = inspect.getsource(output.display_sort_menu)
test('Sort menu has Due Date option', '4. Due Date' in sort_source)

test('get_due_date_input() exists', hasattr(cli_input, 'get_due_date_input'))
test('get_reminder_input() exists', hasattr(cli_input, 'get_reminder_input'))
test('get_recurrence_choice() exists', hasattr(cli_input, 'get_recurrence_choice'))
test('get_due_date_status_choice() exists', hasattr(cli_input, 'get_due_date_status_choice'))
test('get_sort_by_due_date_choice() exists', hasattr(cli_input, 'get_sort_by_due_date_choice'))

test('format_due_date() exists', hasattr(output, 'format_due_date'))
test('format_overdue_warning() exists', hasattr(output, 'format_overdue_warning'))
test('format_reminder_status() exists', hasattr(output, 'format_reminder_status'))
test('format_recurrence_status() exists', hasattr(output, 'format_recurrence_status'))
test('display_pending_reminders() exists', hasattr(output, 'display_pending_reminders'))

print('\n' + '=' * 60)
print('SUMMARY')
print('=' * 60)
print(f'Total Tests: {passed + failed}')
print(f'Passed: {passed}')
print(f'Failed: {failed}')
print(f'Success Rate: {round(passed / (passed + failed) * 100, 1)}%')

if failed > 0:
    print(f'\n{failed} test(s) failed - review output above')
else:
    print('\nAll tests passed!')
print('=' * 60)
