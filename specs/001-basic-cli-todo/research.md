# Research: Basic CLI Todo (Phase I)

**Purpose**: Document technical decisions and research findings for implementation plan
**Date**: 2025-12-31

## Python Version

**Decision**: Python 3.11+

**Rationale**: Python 3.11 is the current stable LTS release with widespread availability. Provides excellent string/Unicode support (required for UTF-8 task titles), clean syntax, and comprehensive standard library. Python 3.11+ includes performance improvements and is compatible across Windows, macOS, and Linux.

**Alternatives Considered**:
- Python 3.9: Still supported but approaching end-of-life
- Python 3.13: Latest release but not as widely adopted

## Dependencies

**Decision**: Standard library only (no external packages)

**Rationale**: Phase I scope is a simple console application with no persistence, networking, or complex UI. The standard library provides:
- `sys` for console I/O
- `datetime` for timestamps
- `typing` for type hints
- Built-in data structures (list, dict)

External dependencies would add unnecessary complexity for Phase I's in-memory requirements.

**Alternatives Considered**:
- `rich` or `prompt_toolkit`: Enhanced CLI libraries - rejected as future-phase concepts
- `click` or `argparse`: CLI frameworks - rejected as overkill for menu-driven interface
- `pydantic`: Data validation - rejected as future-phase (later phases will use SQLModel)

## Data Structure

**Decision**: Python `list` of `dict` objects for in-memory storage

**Rationale**: List preserves insertion order (meets FR-013: display in creation order). Dict objects allow flexible field storage (id, title, status, created_at). Simple, performant, and requires no serialization.

**Alternative Considered**:
- List of custom Task class objects: More structured but adds complexity for Phase I
- Dictionary with ID as key: Faster lookups by ID but requires manual ordering

## Task ID Strategy

**Decision**: Sequential integer counter starting from 1, never reused

**Rationale**: Meets FR-010 (sequential IDs) and FR-011 (non-reusable). Simple integer counter tracks next ID. When a task is deleted, its ID is not reused (meets FR-011). Easy for users to understand and reference.

**Implementation**: Maintain `next_id` counter variable. Increment when adding tasks. Store current ID value in each task.

## CLI Interface Approach

**Decision**: Custom menu loop with `input()` and numbered options

**Rationale**: Simplicity meets all FR-016 through FR-019. No external CLI framework needed. Menu loop:
1. Display numbered options
2. Read user input via `input()`
3. Validate input (numeric, within range)
4. Call appropriate handler function
5. Return to menu (unless exit)

**Alternatives Considered**:
- `argparse` for command-line arguments: Not menu-driven, meets different use case
- `click` library: Overkill, external dependency
- Interactive prompts library: Unnecessary complexity

## Input Validation

**Decision**: Validation functions for task titles and IDs

**Rationale**:
- Task titles: Check length (1-200 chars), not empty/whitespace-only
- Task IDs: Parse as integer, verify exists in list
- Menu options: Parse as integer, verify in valid range

Clear error messages (meets FR-008) guide users to correct input.

## Testing Framework

**Decision**: pytest

**Rationale**: Industry standard for Python testing. Simple syntax, powerful fixtures, excellent documentation. Allows unit tests for models/services and integration tests for CLI workflows.

**Alternatives Considered**:
- `unittest` (standard library): More verbose, less Pythonic
- `nose2`: Less popular, fewer features

## Project Structure

**Decision**: Separated modules (models/, services/, cli/)

**Rationale**: Meets constitution's clean architecture principle (Principle V). Separation of concerns:
- `models/task.py`: Task data model and validation
- `services/todo_service.py`: CRUD operations, in-memory storage
- `cli/menu.py` and `cli/main.py`: User interface, menu loop

This separation enables testability and future extensibility.

## Error Handling Strategy

**Decision**: Try/except blocks with user-friendly messages

**Rationale**:
- Catch `ValueError` for non-numeric input (task IDs, menu options)
- Validate business rules (empty titles, invalid IDs)
- Display clear, actionable error messages (meets FR-008)
- Return to menu after errors (meets FR-018)

Never crash or show stack traces to users.

## Performance Considerations

**Decision**: Linear scan for task lookups (sufficient for Phase I)

**Rationale**: With 1000+ tasks, linear search (O(n)) is negligible. Future phases may require indexing or database for performance. Phase I prioritizes simplicity over optimization.

## UTF-8 Support

**Decision**: Assume UTF-8 terminal encoding

**Rationale**: Modern terminals (Windows, macOS, Linux) support UTF-8 by default. Python 3 handles Unicode strings natively. Task titles can contain emojis and international characters.

## No External Services/Infrastructure

**Decision**: Self-contained application with zero external dependencies

**Rationale**: Meets FR-014 (in-memory only) and FR-015 (data lost on termination). No databases, files, APIs, or network calls. Pure console application.

## Summary

All technical decisions align with:
- Phase I specification requirements
- Constitution principles (clean architecture, phase governance)
- Simplicity and minimal complexity
- Future extensibility (structure allows evolution to Phase II+)

No NEEDS CLARIFICATION markers remain. Ready for Phase 1 design.
