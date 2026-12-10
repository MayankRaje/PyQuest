 PyQuest — Instructor & Learning Guide

**Learn Python through play · Ages 5–11 · Beginner friendly**

PyQuest is an interactive Python learning adventure featuring Pip the robot. It combines storytelling, visual analogies, experimentation and progressive challenges to help beginners understand how code works rather than simply memorizing syntax.

## 1. Learning objectives

By the end of the missions, learners should be able to display a message, store and retrieve a value, predict the result of a conditional, repeat instructions using a loop, and identify and correct a simple coding error. These are intended learning outcomes, not measured classroom results.

## 2. Getting started

### Requirements
- Desktop or laptop with keyboard and mouse.
- Python 3.11 or 3.12 and Pygame Community Edition.
- No prior programming experience is required for learners.

### Run locally
From the PyQuest project root:

```bash
python -m pip install -r requirements.txt
python game/main.py
```

In PyCharm, open the project root, choose a valid Python interpreter in Settings → Project → Python Interpreter, install the requirements in the terminal, then right-click `game/main.py` and select Run. Create a new virtual environment if an old interpreter is invalid.

For a browser-based session, install `requirements-dev.txt` and run `python -m pygbag game`. Open the URL printed in the terminal. See [Deployment instructions](DEPLOYMENT.md) for publishing.

## 3. How to use the game

1. Read the mission objective aloud and discuss its analogy.
2. Predict what the starter code will do.
3. In Guided Mode, select one of the code choices. In Type Code mode, edit the Python program.
4. Click **Run code** and observe the output and feedback.
5. If needed, click **Hint** for progressive guidance.
6. Correct the code and run it again. A successful mission awards one star and unlocks the next.
7. Click **Next** to continue, or revisit an unlocked mission using its tab.

| Control | Function |
|---|---|
| Guided mode / Type code | Switch between answer choices and editable Python |
| Run code | Interpret and validate the current code |
| Hint | Reveal up to two progressive hints |
| Reset | Restore the current mission's starter code |
| Next / Replay | Advance after success or return to the first mission |
| Mission tabs | Review completed or unlocked missions |
| Stars | Show the number of distinct completed missions |

Progress is session-only. Resetting a mission does not erase earned stars. Restarting the application clears session progress.

**Typing controls:** Left/right arrows move the cursor; Home/End move to the start/end of the program; Enter inserts a new line; Tab inserts four spaces; Backspace/Delete remove characters.

## 4. Adapt to the learner

| Ages 5–7 | Ages 8–11 |
|---|---|
| Start with guided choices and read instructions aloud | Use editable code and output predictions |
| Demonstrate a concept with real objects or actions | Explain syntax, indentation and Boolean values |
| Ask short verbal questions and model typing | Request explanations and variations of code |
| Work on one mission at a time | Encourage increasingly independent exploration |

These are recommendations, not rigid age rules. Adjust pacing to reading ability, confidence and accessibility needs. Offer breaks, avoid timed competition, and use verbal participation when typing is difficult.

## 5. Mission-by-mission instructor guide

### Mission 1 — Wake Pip: Print statements

![Print analogy: a message travels through a loudspeaker and is displayed](assets/assets/analogies/print.svg)

**Explain:** `print()` displays a value. A quoted string is a piece of text, like a message on a loudspeaker.

```python
print("Hello")
```

**Teach:** Read the starter message, predict its output, then ask the learner to change it to Hello. Run the code and compare. Try a different message as an extension.

**Check understanding:** What changes if we replace the words inside the quotes?

![Actual Wake Pip mission](assets/assets/screenshots/01-print.png)

### Mission 2 — Pack Treasure: Variables

![Variable analogy: a named treasure box stores the value five](assets/assets/analogies/variables.svg)

**Explain:** A variable is a name that refers to a value. Imagine a box labelled gems with five gems inside.

```python
gems = 5
print(gems)
```

**Teach:** Count five real or imaginary gems, select or type 5, then run. Ask what `print(gems)` retrieves. Predict the output for 8 before trying it.

**Check understanding:** What is the difference between the name gems and its value?

![Actual Pack Treasure mission](assets/assets/screenshots/02-variables.png)

### Mission 3 — Magic Gate: Conditions

![Conditional analogy: rain determines whether to take an umbrella](assets/assets/analogies/conditions.svg)

**Explain:** An if statement makes a decision. If it rains, take an umbrella; otherwise, leave it at home. Pip's key works similarly.

```python
has_key = True
if has_key:
    print("Open")
else:
    print("Closed")
```

**Teach:** Predict the result for False and run the starter. Change to True and observe the gate. Explain that only one branch runs and that indentation shows which statements belong to it.

**Check understanding:** Which branch runs without a key, and why?

![Actual Magic Gate mission](assets/assets/screenshots/03-conditions.png)

### Mission 4 — Jump the River: Loops

![Loop analogy: three repeated claps](assets/assets/analogies/loops.svg)

**Explain:** A loop repeats instructions. Clap three times together, then let Python repeat the jump instruction.

```python
for i in range(3):
    print("Jump")
```

**Teach:** Count each clap, predict the number of output lines, then try the code. Explain that range(3) produces three iterations. Change the count to 2 or 4 as an extension.

**Check understanding:** Why is a loop helpful instead of copying the same instruction repeatedly?

![Actual Jump the River mission](assets/assets/screenshots/04-loops.png)

### Mission 5 — Bug Detective: Debugging

![Debugging analogy: spot the misspelled command, fix it, and retry](assets/assets/analogies/debugging.svg)

**Explain:** Bugs are mistakes in a program. A detective looks for clues, changes one thing, and checks the result.

Incorrect:
```python
prnt("Ready")
```

Correct:
```python
print("Ready")
```

**Teach:** Run the incorrect code, read the feedback together, compare spellings and let the learner fix the missing letter. Run again and celebrate their reasoning.

**Check understanding:** What was the problem and how did you know your change fixed it?

![Actual Bug Detective mission](assets/assets/screenshots/05-debugging.png)

## 6. Teaching methodology

Use **Predict → Try → Observe → Explain** throughout the lesson.

- Predict: ask what the learner thinks will happen and why.
- Try: give them time to choose or edit code independently.
- Observe: compare actual output with their prediction.
- Explain: invite them to describe the concept in their own words.

When a learner struggles, ask a guiding question first, revisit the analogy, then reveal the first hint and only later the second. Praise effort, curiosity and reasoning. Ask permission before taking over the keyboard.

## 7. Suggested 30-minute lesson

| Time | Activity |
|---|---|
| 0–3 min | Introduce Pip and discuss instructions |
| 3–8 min | Print and variables |
| 8–14 min | Conditions and umbrella analogy |
| 14–20 min | Loops and physical clapping activity |
| 20–25 min | Debugging challenge |
| 25–30 min | Reflection and celebration |

Split into shorter sessions whenever necessary; younger learners may benefit from focusing on just one concept per lesson.

## 8. Assessment and differentiation

| Skill | Evidence of understanding |
|---|---|
| Print | Predicts the displayed text |
| Variables | Explains a name and its value |
| Conditions | Predicts both True and False outcomes |
| Loops | Predicts the number of repetitions |
| Debugging | Identifies a typo and verifies its correction |
| Independence | Completes a task with decreasing support |

Assess through observation and conversation, not speed or stars alone. An experimental program can produce useful output without satisfying the mission's specific completion criteria.

## 9. Seven-minute instructor demonstration

1. (0–1 min) Introduce Pip and the locked gate.
2. (1–2 min) Use the real-world key or umbrella analogy.
3. (2–3 min) Explain the Boolean variable has_key.
4. (3–4 min) Ask for a prediction with False and run the starter.
5. (4–5 min) Change to True and observe the result.
6. (5–6 min) Explain if/else and indentation.
7. (6–7 min) Ask the learner to explain the decision and suggest another everyday example.

## 10. Safe learning and troubleshooting

PyQuest interprets a limited Python subset using the Abstract Syntax Tree (AST); it does not directly execute arbitrary learner code with eval or exec. It limits source size, execution steps, output and loop repetitions. Unsupported operations are rejected. It is an educational interpreter, not an unrestricted Python IDE or a production security sandbox.

- If the game fails to launch, check the Python interpreter and install dependencies in that same environment.
- If a mission fails, check exact spelling, capitalization, quotes, colons, indentation and expected output.
- If code uses unsupported Python features, return to the starter and use the mission's supported syntax.
- If the browser build has trouble loading, try the desktop version.

The game requires no accounts and collects no personal information. Adult guidance is recommended for younger learners.

## 11. Teaching philosophy and project scope

PyQuest demonstrates an approach to programming education grounded in familiar analogies, structured practice, encouragement and active experimentation. The goal is to help young learners understand why code works and develop confidence in solving problems. It is a portfolio teaching resource and has not been formally classroom-tested; adapt activities and gather feedback before broader use.
