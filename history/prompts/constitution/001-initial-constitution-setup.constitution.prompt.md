---
id: 001
title: Initial Constitution Setup
stage: constitution
date: 2026-01-30
surface: agent
model: gemini
feature: none
branch: main
user: user
command: /sp.constitution
labels: ["governance", "phase-1", "setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

Project: In-Memory Console Todo Application (Python)

Purpose:
Define non-negotiable rules and quality standards for building a
deterministic, readable, and extensible console-based Todo app
using in-memory data structures.

────────────────────────────────
Core Principles
────────────────────────────────
- Simplicity over complexity
- Deterministic behavior (same input → same output)
- Clear separation of concerns
- Human-readable code (beginner-to-intermediate level)
- Incremental extensibility (future phases)

────────────────────────────────
Key Standards
────────────────────────────────
- No external dependencies (standard Python only)
- No file system or database usage (memory-only)
- All logic must be explicit (no hidden side effects)
- Functions must have single responsibility
- Console output must be predictable and consistent

────────────────────────────────
Code Quality Rules
────────────────────────────────
- Language: Python 3.x
- Style: PEP-8 compliant
- Naming: descriptive and self-explanatory
- Functions preferred over global logic
- Comments explain *why*, not obvious *what*

────────────────────────────────
Data Integrity Rules
────────────────────────────────
- Todos stored only in memory (list/dict)
- Each todo must have:
  - id (unique, incremental integer)
  - title (non-empty string)
  - completed (boolean)
- IDs must never be reused within a session

────────────────────────────────
Interaction Rules
────────────────────────────────
- Console-based menu only
- App must not crash on invalid input
- User feedback required for every action
- Menu must loop until explicit exit

────────────────────────────────
Constraints
────────────────────────────────
- Single Python file (Phase I)
- No persistence between runs
- No randomness
- No concurrency
- No AI features in Phase I

────────────────────────────────
Testing & Validation
────────────────────────────────
- Manual console testing sufficient for Phase I
- All edge cases must be handled gracefully:
  - Empty todo list
  - Invalid IDs
  - Invalid menu input

────────────────────────────────
Success Criteria
────────────────────────────────
- App runs via: `python todo_app.py`
- All CRUD operations work correctly
- Zero runtime exceptions during normal use
- Code readable by CS beginner (Grade 10–12)
- Ready foundation for Phase II (persistence/testing)

────────────────────────────────
Phase Alignment
────────────────────────────────
Phase I: In-Memory Console Todo App  ✅

## Response snapshot

Updated constitution to v1.0.0 defining Phase I rules for In-Memory Console Todo App.

## Outcome

- ✅ Impact: Established project governance and core principles.
- 🧪 Tests: N/A
- 📁 Files: Updated constitution.md
- 🔁 Next prompts: /sp.plan, /sp.specify
- 🧠 Reflection: Initial setup complete.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
