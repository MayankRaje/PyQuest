# PyQuest 🐍
**Learn Python through play.** An educational adventure for children aged 5–11, built with Python and Pygame.

PyQuest is a portfolio project for a Python instructor role. Children help Pip the robot complete five missions by choosing or typing real beginner Python code, then testing the result. It is designed for adult-guided learning at ages 5–7 and increasingly independent exploration at ages 8–11.

![PyQuest screenshot](preview.png)

## What learners discover

| Mission | Concept | Learning objective |
|---|---|---|
| Wake Pip | Print | Display a message |
| Pack treasure | Variables | Store and retrieve a value |
| Magic gate | Conditions | Make a decision with if/else |
| Jump the river | Loops | Repeat a command using range |
| Bug detective | Debugging | Identify and fix a misspelled instruction |

Features: progressive unlocking, five completion stars, animated original robot artwork, real Python syntax, guided answer choices, editable code, two hints per mission, supportive feedback, and a reset button.

## Run on your computer

Use Python 3.11 or 3.12.

```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell instead: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python game/main.py
```

Click an answer choice and **Run code** in guided mode. Click **Type code** to edit with a keyboard. Left/right arrows move the cursor; Home/End jump to the beginning/end of the program; Enter inserts a line and Tab inserts four spaces. Use Hint if stuck. Completing a mission unlocks the next. Progress is session-only.

## Browser demo with Pygbag

```bash
python -m pip install -r requirements-dev.txt
python -m pygbag game
```

Open the local URL printed by Pygbag (normally http://localhost:8000), then click the canvas if needed. First load requires internet for the WebAssembly runtime. Guided mode works with a mouse; typing mode is intended for a physical keyboard. The canvas has a fixed logical resolution of 1040×720.

To build static files:
```bash
python -m pygbag --build game
```

The output is normally `game/build/web/`. See [DEPLOYMENT.md](DEPLOYMENT.md) for GitHub Pages and publishing steps.

## Tests
```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

The tests check every mission's solution, incorrect starter, guided choices, restricted interpreter behavior and concept requirements.

## Safety and architecture

`game/main.py` contains the Pygame presentation and session state; `game/lessons.py` defines lessons and their feedback; `game/engine.py` parses code with Python's AST and interprets a small subset without eval, exec, subprocesses or imports. It accepts simple literal values, assignments, print, if/else, equality comparisons and bounded range loops. Source size, AST size, number size, loop iterations, output and execution steps are limited. It does not expose host functions, filesystem or network access. This is an educational subset, not a general-purpose Python sandbox or a guarantee of production-grade security.

No account, backend, analytics or personal details are required. All visuals are created by drawing code. Browser runtime assets are supplied by Pygbag's runtime distribution.

## Teaching resources

See [TEACHER_GUIDE.md](TEACHER_GUIDE.md) for age adaptations, lesson objectives, explanations, demo structure, and reflection questions.

## Educational Purpose

PyQuest is an open-source educational project designed to make Python
programming accessible and engaging for children aged 5–11 through
interactive gameplay, visual analogies, and coding challenges.

The project showcases a combination of Python development, curriculum
design, gamified learning, and beginner-friendly instructional strategies.

For detailed lesson plans, teaching methodologies, and learning
activities, refer to the [Teacher's Guide](TEACHER_GUIDE.md).
