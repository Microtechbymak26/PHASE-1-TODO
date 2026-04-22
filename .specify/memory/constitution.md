<!-- Sync Impact Report
Version Change: Template -> 1.0.0
Modified Principles:
- Added: I. Simplicity & Determinism
- Added: II. Architecture & Separation
- Added: III. Data Integrity (Memory-Only)
- Added: IV. Interaction & Stability
- Added: V. Code Quality & Readability
Added Sections:
- Success Criteria
- Testing & Validation
Templates requiring updates:
- None (✅ Validated against plan/spec/tasks templates)
Follow-up TODOs:
- None
-->

# In-Memory Console Todo Application (Python) Constitution

## Core Principles

### I. Simplicity & Determinism
Simplicity is preferred over complexity. The application must exhibit deterministic behavior (same input → same output). All logic must be explicit with no hidden side effects. For Phase I, no AI features or randomness are permitted.

### II. Architecture & Separation
Clear separation of concerns is mandatory. Functions must have a single responsibility and are strictly preferred over global logic. No external dependencies are allowed (standard Python only).
**Constraint**: For Phase I, the entire application must be contained in a single Python file.

### III. Data Integrity (Memory-Only)
Todos must be stored only in memory (list/dict). No file system or database usage is permitted.
**Data Rules**:
- Each todo must have a unique, incremental integer ID (never reused within a session).
- Each todo must have a non-empty title string.
- Each todo must have a boolean completed status.

### IV. Interaction & Stability
The interface is strictly a console-based menu that loops until explicit exit. The application must NEVER crash on invalid input. User feedback is required for every action. All menu inputs and edge cases (e.g., empty lists, invalid IDs) must be handled gracefully.

### V. Code Quality & Readability
Code must be written in Python 3.x and be PEP-8 compliant. Naming must be descriptive and self-explanatory. The code must be readable by a Computer Science beginner (Grade 10–12 level). Comments should explain *why* something is done, not the obvious *what*.

## Success Criteria

- **Execution**: App runs via `python todo_app.py`.
- **Functionality**: All CRUD operations work correctly.
- **Stability**: Zero runtime exceptions during normal use.
- **Readability**: Code meets the "Grade 10–12 beginner" readability standard.
- **Future-Proofing**: Provides a ready foundation for Phase II (persistence/testing).

## Testing & Validation

**Phase I Scope**: Manual console testing is sufficient.
**Mandatory Checks**:
- Empty todo list handling.
- Invalid ID handling (update/delete non-existent items).
- Invalid menu input handling (non-integers, out-of-bounds).
- Whitespace-only title handling.

## Governance

This constitution defines the non-negotiable rules for **Phase I** of the project.

- **Amendments**: Require documentation and approval.
- **Phase Constraints**: All changes must respect the "Phase I" scope constraints (e.g., single file, no persistence) until a **Phase II** amendment is formally ratified.
- **Compliance**: All code reviews must verify compliance with these principles.

**Version**: 1.0.0 | **Ratified**: 2026-01-30 | **Last Amended**: 2026-01-30