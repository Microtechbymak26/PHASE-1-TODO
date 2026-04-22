---
description: "Task list template for feature implementation"
---

# Tasks: In-Memory Python Console Todo Application

**Input**: Design documents from `/specs/001-python-console-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Manual testing via console is required. Automated tests are out of scope for Phase I.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Initialize Python environment with `uv` (or check python 3.13+) in root
- [x] T002 Create empty `todo_app.py` in root
- [x] T003 [P] Add file header/docstring to `todo_app.py` stating purpose and version

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Define `Todo` type hint (dict structure) in `todo_app.py`
- [x] T005 Initialize global `todos` list and `next_id` counter in `todo_app.py`
- [x] T006 Implement `get_user_input` helper function with validation logic in `todo_app.py`
- [x] T007 Implement basic `main` function with infinite loop and exit condition in `todo_app.py`
- [x] T008 Implement `print_menu` function in `todo_app.py`
- [x] T009 Wire up `main` to call `print_menu` and handle "Exit" choice in `todo_app.py`

**Checkpoint**: Application runs, shows menu, accepts input, loops, and exits cleanly.

## Phase 3: User Story 1 - Add Todo (Priority: P1) 🎯 MVP

**Goal**: Allow users to add new tasks with titles.

**Independent Test**: Run app, select "Add", enter title, verify success message.

### Implementation for User Story 1

- [x] T010 [US1] Implement `add_todo` logic function (updates state) in `todo_app.py`
- [x] T011 [US1] Implement `handle_add_todo` CLI wrapper (prompts/prints) in `todo_app.py`
- [x] T012 [US1] Wire up "Add Todo" menu option in `main` loop in `todo_app.py`

**Checkpoint**: User can add items (even if they can't see them listed yet).

## Phase 4: User Story 2 - View Todos (Priority: P1)

**Goal**: Display the list of tasks.

**Independent Test**: Add items (blindly or via US1), then select "View" to see them formatted.

### Implementation for User Story 2

- [x] T013 [US2] Implement `get_all_todos` logic function in `todo_app.py`
- [x] T014 [US2] Implement `handle_view_todos` CLI wrapper (formats output) in `todo_app.py`
- [x] T015 [US2] Wire up "View Todos" menu option in `main` loop in `todo_app.py`

**Checkpoint**: User can see the items they added. MVP functionality achieved (Add + View).

## Phase 5: User Story 3 - Mark Todo as Complete (Priority: P2)

**Goal**: Update task status to completed.

**Independent Test**: View list, select "Complete", enter ID, View list again to verify `[x]`.

### Implementation for User Story 3

- [x] T016 [US3] Implement `mark_todo_complete` logic function in `todo_app.py`
- [x] T017 [US3] Implement `handle_complete_todo` CLI wrapper (prompts for ID) in `todo_app.py`
- [x] T018 [US3] Wire up "Mark Complete" menu option in `main` loop in `todo_app.py`

**Checkpoint**: Tasks can be marked done.

## Phase 6: User Story 4 - Update Todo (Priority: P3)

**Goal**: Modify task titles.

**Independent Test**: View list, select "Update", enter ID + new title, View list again to verify change.

### Implementation for User Story 4

- [x] T019 [US4] Implement `update_todo_title` logic function in `todo_app.py`
- [x] T020 [US4] Implement `handle_update_todo` CLI wrapper (prompts for ID/Title) in `todo_app.py`
- [x] T021 [US4] Wire up "Update Todo" menu option in `main` loop in `todo_app.py`

**Checkpoint**: Tasks can be renamed.

## Phase 7: User Story 5 - Delete Todo (Priority: P3)

**Goal**: Remove tasks.

**Independent Test**: View list, select "Delete", enter ID, View list again to verify removal.

### Implementation for User Story 5

- [x] T022 [US5] Implement `delete_todo` logic function in `todo_app.py`
- [x] T023 [US5] Implement `handle_delete_todo` CLI wrapper (prompts for ID) in `todo_app.py`
- [x] T024 [US5] Wire up "Delete Todo" menu option in `main` loop in `todo_app.py`

**Checkpoint**: Full CRUD lifecycle complete.

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements and final validation

- [x] T025 Review `todo_app.py` against PEP-8 standards (naming, whitespace)
- [x] T026 Add final error handling catch-all in `main` loop to prevent any crash in `todo_app.py`
- [x] T027 Run full manual validation suite (all 5 stories + edge cases)
- [x] T028 Update `README.md` with "How to Run" instructions (or verify `quickstart.md` covers it)

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Setup. BLOCKS all user stories.
- **User Stories (Phase 3-7)**: Depend on Foundational.
  - US1 (Add) & US2 (View) are effectively independent but symbiotic (hard to verify Add without View, hard to demo View without Add).
  - US3, US4, US5 depend on US1/US2 implicitly for meaningful testing (need items to act on).
- **Polish (Phase 8)**: Depends on all implementation.

### Implementation Strategy

1. **Skeleton First**: Get the menu loop running (Phase 1 + 2).
2. **Data First**: Implement Add (Phase 3) so we have data.
3. **Visibility**: Implement View (Phase 4) so we can see data.
4. **Actions**: Implement Complete/Update/Delete (Phase 5-7).
5. **Verify**: Full manual test.
