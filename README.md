# Habit Tracking Application

## 1. Project Overview

A command-line Habit Tracking Application developed in Python for the
Object-Oriented and Functional Programming with Python module at
IU International University of Applied Sciences.

The application allows users to create, manage, and analyse daily
and weekly habits using object-oriented programming, functional
programming techniques, and SQLite database persistence.

The objective is to help users monitor their habits, record
completions, and evaluate their consistency over time.

## 2. Features

- Create daily and weekly habits.
- Record habit completions with date and time.
- Store habit creation timestamps.
- View all currently tracked habits.
- Filter habits by daily or weekly periodicity.
- Calculate the longest streak for a selected habit.
- Identify the overall longest streak across all habits.
- Display multiple habits when their normalized streaks are tied.
- Save and retrieve habit data using SQLite.
- Delete habits and their associated completion histories.
- Optionally load five predefined habits with four weeks of
  simulated tracking data.

## 3. Technologies

- Python 3.7 or later
- SQLite
- pytest
- Visual Studio

The application uses Python standard library modules, including
datetime and sqlite3. No external runtime dependencies are required.

pytest is required to execute the automated tests.

## 4. Project Structure

```text
habit_tracking_app/
├── habit_tracking_app.py
├── test_habit_tracking.py
└── README.md
```

The application automatically generates a local SQLite database
named habits.db when it runs.

| File | Description |
|---|---|
| habit_tracking_app.py | Main application, classes, analytics, database functions, and CLI |
| test_habit_tracking.py | Automated unit tests |
| README.md | Project documentation |
| habits.db | Locally generated SQLite database |

## 5. Installation and Usage

### 5.1 Prerequisites

Ensure Python 3.7 or later is installed.

Check the installed Python version:

```bash
python --version
```

### 5.2 Running the Application

Open a terminal in the project directory and execute:

```bash
python habit_tracking_app.py
```

When prompted, enter yes to load the demonstration dataset or
no to continue without inserting sample habits.

### 5.3 Main Menu

```text
===== HABIT TRACKING APP =====

1. Create a habit
2. View all habits
3. Complete a habit
4. Habit analytics
5. Delete a habit
6. Exit
```

| Option | Description |
|---|---|
| 1 | Create a daily or weekly habit |
| 2 | View all habits or filter by periodicity |
| 3 | Record a completion for a selected habit |
| 4 | Analyse individual or overall longest streaks |
| 5 | Delete a habit and its completion history |
| 6 | Exit the application |

Changes are saved to the SQLite database and remain available
when the application is restarted.

## 6. Application Design

### 6.1 Object-Oriented Programming

The application uses two main classes.

#### Habit

Represents an individual habit and its completion history.

Attributes:

- id: Unique database identifier.
- name: Name of the habit.
- periodicity: Daily or weekly frequency.
- created_at: Habit creation timestamp.
- completions: List of completion timestamps.

Methods:

- complete(): Records a completion in memory.
- get_longest_streak(): Returns the longest streak for the habit.

#### HabitTracker

Manages the collection of habits during an application session.

Attributes:

- habits: List of tracked Habit objects.

Methods:

- add_habit(): Adds a habit to the collection.

### 6.2 Functional Programming

Habit analytics are implemented through separate functions that
process habit data without modifying the original habit collection
or completion histories.

The four principal analytics functions are:

| Function | Purpose |
|---|---|
| get_all_habits() | Returns a list of all tracked habits |
| filter_habits_by_periodicity() | Returns habits matching a specified periodicity |
| get_habit_longest_streak() | Calculates the longest streak for a selected habit |
| get_overall_longest_streak() | Identifies habits sharing the highest positive normalized streak |

Supporting functions handle completion-date extraction, daily and
weekly streak calculations, and streak normalization.

### 6.3 Database Persistence

SQLite provides persistent local storage through two related tables.

#### Habits Table

| Column | Description |
|---|---|
| id | Primary key |
| name | Habit name |
| periodicity | Daily or weekly frequency |
| created_at | Habit creation timestamp |

#### Completions Table

| Column | Description |
|---|---|
| id | Primary key |
| habit_id | Identifier of the associated habit |
| completion_time | Completion date and time |

The tables have a one-to-many relationship: one habit can have
multiple completion records.

When a habit is deleted, its associated completion records are
deleted before the habit itself.

Saved habits and their completion histories are reconstructed
as Habit objects when the application starts.

## 7. Streak Analysis

### 7.1 Daily Streaks

Daily streaks are calculated using consecutive calendar days.

Completion dates are extracted, duplicate dates are removed,
and the remaining dates are sorted chronologically.

A missed day interrupts the streak.

For example:

| Day | Completed |
|---|---|
| Monday | Yes |
| Tuesday | Yes |
| Wednesday | No |
| Thursday | Yes |
| Friday | Yes |
| Saturday | Yes |
| Sunday | Yes |

Longest streak: 4 days.

### 7.2 Weekly Streaks

Weekly streaks are calculated using consecutive calendar weeks,
with Monday representing the beginning of each week.

Multiple completions within the same calendar week count as
one completed week for streak calculation.

A missed calendar week interrupts the streak.

### 7.3 Overall Longest Streak

Daily and weekly streaks use different units. To compare them,
weekly streaks are converted into day-equivalent values.

- Daily streak: original streak value.
- Weekly streak: original streak value multiplied by seven.

For example:

| Habit | Original streak | Normalized value |
|---|---|---|
| Reading | 10 days | 10 |
| Grocery Shopping | 2 weeks | 14 |

Grocery Shopping has the highest normalized streak.

Normalization represents the duration associated with completed
periods rather than the number of individual daily completions.

The original streak value and periodicity are preserved when
displaying results to the user.

If multiple habits share the highest positive normalized value,
all tied habits are displayed.

If no completed streaks exist, the application reports that
no completed habit streaks are available.

## 8. Sample Dataset

The application provides five predefined demonstration habits.

| Habit | Periodicity |
|---|---|
| Reading a Book | Daily |
| Reading the Bible | Daily |
| Going to the Gym | Daily |
| Grocery Shopping | Weekly |
| Checking Investment Performance | Weekly |

The dataset covers a 28-day period ending on the previous day.

Daily habits contain a mixture of completed and missed days.
Weekly habits contain one completion in each of four consecutive
calendar weeks.

The demonstration habits are assigned simulated creation
timestamps preceding their completion records.

This ensures that demonstration completions do not occur before
habit creation or in the future.

Sample data is inserted only when the database contains no habits,
preventing repeated insertion into an existing habit collection.

All demonstration records are simulated and do not represent
actual user activity.

## 9. Automated Testing

Automated testing is performed using pytest.

### 9.1 Installing pytest

```bash
python -m pip install pytest
```

### 9.2 Running Tests

For detailed test results:

```bash
python -m pytest -v
```

For a concise test summary:

```bash
python -m pytest -q
```

### 9.3 Test Coverage

The automated tests cover:

- Habit creation.
- Adding habits to the tracker.
- Completion tracking.
- Daily and weekly streak calculations.
- Duplicate weekly completions.
- Empty completion histories.
- Database saving and retrieval.
- Habit deletion.
- Completion persistence.
- Removal of associated completion records.
- Creation timestamp persistence.
- Unique completion-date extraction.
- Filtering by periodicity.
- Streak normalization.
- Individual habit streak analysis.
- Overall longest streak analysis.
- Handling tied longest streaks.
- Handling empty habit collections.
- Retrieving all tracked habits.
- Preservation of the original habit collection.

### 9.4 Final Test Results

Latest recorded result:

```text
32 passed
```

All 32 automated tests passed against the final implementation.

Database-related tests use temporary databases to avoid modifying
the application's normal local database.

## 10. Portfolio Development Phases

### Phase 1 — Conception

Defined the project objectives, requirements, programming approach,
application structure, and SQLite database design.

Status: Completed and approved.

### Phase 2 — Development and Presentation

Implemented the initial Python application, SQLite persistence,
habit management, streak calculations, and automated testing.

Prepared a presentation describing the methodology, architecture,
implementation, testing, and development challenges.

Status: Completed, with tutor approval to proceed.

### Phase 3 — Finalization

Extended the functional analytics capabilities, integrated the
analytics functions into the command-line interface, corrected
demonstration timestamps, and expanded automated testing.

The test suite increased from 15 to 32 passing tests.

Status: Implementation and automated testing completed.
Final portfolio submission pending.

## 11. Limitations

- The application uses a command-line interface rather than a
  graphical user interface.
- Data is stored locally without cloud synchronization.
- Demonstration data is simulated.
- Overall streak comparisons use normalized period durations,
  rather than actual daily completion counts.
- Habits created before creation-timestamp support was introduced
  may not retain their original creation timestamps.

## 12. Potential Future Improvements

Possible extensions include:

- A graphical user interface.
- Habit reminders and notifications.
- Visual progress charts.
- Additional habit periodicities.
- Data export and backup functionality.
- Cloud synchronization.

These features are outside the scope of the current implementation.

## 13. Conclusion

The Habit Tracking Application demonstrates the practical
combination of object-oriented and functional programming
techniques in Python.

The application supports habit management, persistent storage,
daily and weekly streak calculations, and functional analytics
through an interactive command-line interface.

The final implementation was evaluated using 32 automated tests,
all of which passed successfully.