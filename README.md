# Pomodoro Phone Access Timer

## 1. Project Topic

This project is a Python application called **Pomodoro Phone Access Timer**.

The system helps users manage study or work time using Pomodoro time slots. The special feature of this project is that phone access is allowed only after selected focus sessions.

For example:

```text
1. Focus time
2. Short break
3. Focus time
4. Phone access
```

This helps users reduce phone distraction and stay focused.

---

## 2. Problem Description

Many students lose concentration because they use their phones too often while studying. This project solves that problem by creating a timer system where the user can use the phone only during allowed phone access slots.

The user can choose:

- focus time duration
- short break duration
- phone access duration
- number of focus rounds
- how often phone access is allowed

---

## 3. How the Application Works

When the program starts, the user sees a menu:

```text
===== POMODORO PHONE ACCESS TIMER =====
1. Create new Pomodoro plan
2. Load saved progress
3. Show current plan
4. Run next slot
5. Show statistics
6. Show completed history
7. Save progress
0. Exit
```

The user can create a new plan, run the next time slot, save progress, load progress, and view statistics.

After a slot is completed, the program marks it as completed and saves progress automatically.

---

## 4. Example Plan

If the user enters:

```text
Focus minutes: 25
Short break minutes: 5
Phone access minutes: 10
Number of focus rounds: 4
Phone access every N focus slots: 2
```

The program creates this plan:

```text
1. Focus - 25 minutes
2. Short break - 5 minutes
3. Focus - 25 minutes
4. Phone access - 10 minutes
5. Focus - 25 minutes
6. Short break - 5 minutes
7. Focus - 25 minutes
8. Phone access - 10 minutes
```

Phone access is allowed after every second focus slot.

---

## 5. Project Structure

```text
Final project/
│── main.py
│── README.md
│── requirements.txt
│
├── pomodoro/
│   │── __init__.py
│   │── models.py
│   │── utils.py
│   │── storage.py
│   │── manager.py
│
└── tests/
    │── __init__.py
    │── test_pomodoro.py
```

---

## 6. File Descriptions

### main.py

This is the entry point of the program. It shows the menu, reads user input, and connects the user interface with the main project logic.

### pomodoro/models.py

This file contains the main OOP classes:

- `TimeSlot`
- `FocusSlot`
- `ShortBreakSlot`
- `PhoneAccessSlot`

`TimeSlot` is the parent class. Other slot classes inherit from it.

### pomodoro/manager.py

This file contains the main logic of the system. The `PomodoroManager` class creates the plan, runs slots, saves progress, loads progress, and shows statistics.

This file also includes a custom iterator and a generator.

### pomodoro/storage.py

This file saves and loads data using JSON and CSV.

Progress is saved in:

```text
data/progress.json
```

History is exported to:

```text
data/history.csv
```

### pomodoro/utils.py

This file contains helper functions, regex validation, and the custom decorator.

### tests/test_pomodoro.py

This file contains unit tests for checking the main logic of the project.

---

## 7. Python Concepts Used

This project uses:

- control flow
- loops
- lists
- dictionaries
- sets
- functions
- modules
- packages
- JSON
- CSV
- regex
- unit tests

---

## 8. OOP Concepts Used

### Encapsulation

The project uses internal attributes with `_`, for example:

```python
self._duration_minutes
self._slot_type
self._completed
```

### Inheritance

`FocusSlot`, `ShortBreakSlot`, and `PhoneAccessSlot` inherit from `TimeSlot`.

Example:

```python
class FocusSlot(TimeSlot):
```

### Polymorphism

All slot classes have the same method:

```python
get_message()
```

But each class gives a different message.

For example:

- `FocusSlot` says that the phone is locked.
- `ShortBreakSlot` says that the user can rest without phone.
- `PhoneAccessSlot` says that phone access is allowed.

### Association

`PomodoroManager` is associated with many `TimeSlot` objects. It creates, stores, runs, and controls them.

---

## 9. Data Persistence

The project uses JSON and CSV for saving data.

JSON is used to save and load progress. CSV is used to export history in table format.

This allows the user to close the program and continue later.

---

## 10. Decorator

The project uses a custom decorator:

```python
@log_action
```

It prints log messages before and after important actions.

Example:

```text
[LOG] Running action: create_plan
[LOG] Finished action: create_plan
```

---

## 11. Iterator and Generator

The project includes a custom iterator called `SlotIterator`. It helps go through slots one by one.

The project also includes a generator:

```python
completed_slots_generator()
```

It yields only completed slots and is used to show completed history.

---

## 12. Regex

Regex is used to validate user input.

The system accepts only numbers from 1 to 120.

Example:

```python
DURATION_PATTERN = r"^[1-9][0-9]?$|^120$"
```

Valid input:

```text
25
60
120
```

Invalid input:

```text
abc
0
-5
150
```

---

## 13. How to Run the Project

Open terminal in the main project folder and run:

```bash
python main.py
```

Or:

```bash
py main.py
```

---

## 14. How to Run Tests

Run this command:

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Or:

```bash
py -m unittest discover -s tests -p "test_*.py"
```

Expected result:

```text
.......
----------------------------------------------------------------------
Ran 7 tests in 0.01s

OK
```

---

## 15. Unit Tests

The project includes 7 unit tests.

They check:

1. Correct duration validation
2. Incorrect duration validation
3. Pomodoro plan creation
4. Phone access logic
5. Polymorphism
6. Saving and loading progress
7. Completed slots generator

---

## 16. Requirements

This project uses only Python standard library modules.

Used modules:

- `time`
- `os`
- `csv`
- `json`
- `re`
- `unittest`
- `datetime`
- `uuid`
- `functools`
- `shutil`

Recommended Python version:

```text
Python 3.10+
```

---

## 17. Individual Contributions

### Member 1 — User Interface Lead

Responsible for:

- `main.py`
- menu system
- user input
- program flow

### Member 2 — OOP and Models Lead

Responsible for:

- `pomodoro/models.py`
- `TimeSlot`
- `FocusSlot`
- `ShortBreakSlot`
- `PhoneAccessSlot`

### Member 3 — Storage and Data Lead

Responsible for:

- `pomodoro/storage.py`
- JSON saving and loading
- CSV export
- data folder management

### Member 4 — Logic and Testing Lead

Responsible for:

- `pomodoro/manager.py`
- timer logic
- iterator
- generator
- statistics
- unit tests

If this project was completed individually, all parts were completed by one student.

---

## 18. Conclusion

The **Pomodoro Phone Access Timer** is a real-world productivity application.

It helps users focus on study or work, control phone usage, save progress, and continue later.

The project demonstrates important Python topics such as OOP, file handling, modules, packages, decorator, iterator, generator, regex, and unit testing.