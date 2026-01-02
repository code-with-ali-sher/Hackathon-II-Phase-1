---
id: "010"
title: "Phase II Technical Plan"
stage: "plan"
date: "2026-01-02"
surface: "agent"
model: "sonnet-4-5-20250929"
feature: "002-advanced-todo-features"
branch: "002-advanced-todo-features"
user: "User"
command: "/sp.plan"
labels: ["todo-app","phase2","technical-plan","due-dates","reminders","recurring"]
links:
  spec: "specs/002-advanced-todo-features/spec.md"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
  - "specs/002-advanced-todo-features/plan.md"
  - "specs/002-advanced-todo-features/data-model.md"
  - "specs/002-advanced-todo-features/research.md"
  - "specs/002-advanced-todo-features/quickstart.md"
  - "specs/002-advanced-todo-features/contracts/service-api.md"
  - "specs/002-advanced-todo-features/contracts/cli-api.md"
  - "CLAUDE.md"
tests: []
---

## Prompt

Execute /sp.plan to create the Advanced Level technical plan for the Evolution of Todo project. This Advanced Level technical plan must fully guide task generation and implementation without ambiguity.

The technical plan must include 8 sections covering:

1. **Upgrade Strategy** - How Advanced features integrate with existing Intermediate system while preserving backward compatibility
2. **Extended Task Data Model Strategy** - Complete definition of new data structures for due dates, reminders, and recurrence (datetime, enums, flags)
3. **Recurring Task Handling Logic** - Complete algorithm for auto-generating new task instances on completion (due date recalculation, attribute copying, history preservation)
4. **Reminder Processing Strategy** - How reminders trigger without background workers (user-initiated checks, list display triggers, acknowledgment flow)
5. **Time-Based Task State Evaluation** - How to determine overdue, upcoming, due today, no due date states for filtering and display
6. **API or Interaction Flow Changes** - How CLI menu and workflows change to accommodate new features (new menu options, extended add/update flows, display enhancements)
7. **Error Handling and Validation** - Input validation rules for date/time fields, edge cases (DST, past dates, month-end), user-friendly error messages
8. **Separation of Responsibilities** - Clear boundaries between domain models, service layer, and CLI presentation layer

## Response snapshot

**8 Technical Plan Sections Completed**:

1. **Upgrade Strategy** - Phased approach (2.1-2.4) preserving all Phase I features
2. **Data Model** - 6 new fields added to Task (due_date, reminder_time, reminder_acknowledged, is_recurring, recurrence_pattern, original_task_id)
3. **Recurring Logic** - Complete algorithm with daily/weekly/monthly calculations including monthly edge case (Jan 31 -> Feb 28)
4. **Reminder Strategy** - No-background-worker design with explicit check, implicit list check, and time-based display triggers
5. **Time Evaluation** - is_overdue(), is_due_today(), is_upcoming(), has_no_due_date() utilities
6. **API Changes** - 4 new menu options, extended add/update flows, enhanced list display
7. **Error Handling** - Comprehensive validation rules and edge case handling
8. **Layer Separation** - models/services/cli/lib boundaries with specific responsibilities

**Supporting Artifacts Created**:
- `research.md` - 6 research questions resolved
- `data-model.md` - Full extended entity definitions
- `contracts/service-api.md` - Service layer API contracts
- `contracts/cli-api.md` - CLI layer API contracts
- `quickstart.md` - Implementation guide with code examples
- `plan.md` - Main technical plan document

**Files Modified**: CLAUDE.md updated with Active Features section

## Outcome

- ✅ Impact: Complete technical plan ready for /sp.tasks
- 🧪 Tests: No tests created (planning phase)
- 📁 Files: 7 files created/updated
- 🔁 Next prompts: /sp.tasks for implementation tasks, or /sp.clarify for questions
- 🧠 Reflection: Plan preserves Phase I compatibility while enabling time-based intelligence

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A (planning phase)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
