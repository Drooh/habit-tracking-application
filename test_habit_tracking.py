
import sqlite3
import pytest

from datetime import datetime



from habit_tracking_app import (
    Habit,
    HabitTracker,
    calculate_longest_streak,
    calculate_weekly_streak,
    get_habit_longest_streak,
    initialize_database,
    normalize_streak,
    save_habit_to_database,
    load_habits_from_database,
    save_completion_to_database,
    delete_habit_from_database,
    get_unique_completion_dates,
    filter_habits_by_periodicity,
    get_overall_longest_streak,
    get_all_habits,
)


def test_create_habit():
    habit = Habit("Reading", "daily")
    assert habit.name == "Reading"
    assert habit.periodicity == "daily"


def test_add_habit():
    tracker = HabitTracker()
    tracker.add_habit(Habit("Exercise", "weekly"))
    assert len(tracker.habits) == 1


def test_complete_habit():
    habit = Habit("Reading", "daily")
    habit.complete()
    assert len(habit.completions) == 1


def test_daily_streak():
    dates = [
        datetime(2026, 11, 1).date(),
        datetime(2026, 11, 2).date(),
        datetime(2026, 11, 3).date(),
    ]
    assert calculate_longest_streak(dates) == 3


def test_weekly_streak():
    completions = [
        datetime(2026, 11, 2),
        datetime(2026, 11, 9),
        datetime(2026, 11, 16),
    ]
    assert calculate_weekly_streak(completions) == 3


def test_duplicate_weekly_completions():
    completions = [
        datetime(2026, 11, 2),
        datetime(2026, 11, 4),
        datetime(2026, 11, 9),
    ]
    assert calculate_weekly_streak(completions) == 2


def test_empty_streak():
    assert calculate_longest_streak([]) == 0
    assert calculate_weekly_streak([]) == 0



@pytest.fixture
def temporary_database(tmp_path, monkeypatch):
    database_path = tmp_path / "habits.db"

    original_connect = sqlite3.connect

    def connect_to_test_database(database):
        return original_connect(str(database_path))

    monkeypatch.setattr(
        "habit_tracking_app.sqlite3.connect",
        connect_to_test_database
    )

    initialize_database()
    return database_path


def test_save_habit_to_database(temporary_database):
    habit = Habit("Swimming", "weekly")

    save_habit_to_database(habit)

    assert habit.id is not None


def test_load_habit_from_database(temporary_database):
    habit = Habit("Reading", "daily")
    save_habit_to_database(habit)

    tracker = HabitTracker()
    load_habits_from_database(tracker)

    assert len(tracker.habits) == 1
    assert tracker.habits[0].name == "Reading"


def test_delete_habit_from_database(temporary_database):
    habit = Habit("Walking", "daily")
    save_habit_to_database(habit)

    delete_habit_from_database(habit)

    tracker = HabitTracker()
    load_habits_from_database(tracker)

    assert len(tracker.habits) == 0


def test_completion_persistence(temporary_database):
    habit = Habit("Swimming", "weekly")
    save_habit_to_database(habit)

    save_completion_to_database(habit)

    tracker = HabitTracker()
    load_habits_from_database(tracker)

    loaded_habit = tracker.habits[0]

    assert len(loaded_habit.completions) == 1
    assert calculate_weekly_streak(loaded_habit.completions) == 1


def test_deletion_removes_completion_history(temporary_database):
    habit = Habit("Walking", "daily")
    save_habit_to_database(habit)
    save_completion_to_database(habit)

    habit_id = habit.id
    delete_habit_from_database(habit)

    connection = sqlite3.connect("habits.db")
    remaining = connection.execute(
        "SELECT COUNT(*) FROM completions WHERE habit_id = ?",
        (habit_id,)
    ).fetchone()[0]
    connection.close()

    assert remaining == 0


def test_unique_completion_dates():
    completions = [
        datetime(2026, 11, 2, 9, 0),
        datetime(2026, 11, 2, 18, 0),
        datetime(2026, 11, 3, 10, 0),
    ]

    result = get_unique_completion_dates(completions)

    assert result == [
        datetime(2026, 11, 2).date(),
        datetime(2026, 11, 3).date(),
    ]

    assert len(completions) == 3

def test_filter_habits_by_periodicity():
    habits = [
        Habit("Reading", "daily"),
        Habit("Exercise", "daily"),
        Habit("Shopping", "weekly")
    ]

    daily_habits = filter_habits_by_periodicity(habits, "daily")
    weekly_habits = filter_habits_by_periodicity(habits, "weekly")

    assert len(daily_habits) == 2
    assert len(weekly_habits) == 1

    assert daily_habits[0].name == "Reading"
    assert daily_habits[1].name == "Exercise"
    assert weekly_habits[0].name == "Shopping"

    # Filtering must not modify the original collection.
    assert len(habits) == 3

def test_creation_date_persistence(temporary_database):
    habit = Habit("Reading", "daily")
    original_creation_date = habit.created_at

    save_habit_to_database(habit)

    tracker = HabitTracker()
    load_habits_from_database(tracker)

    assert len(tracker.habits) == 1
    assert tracker.habits[0].created_at == original_creation_date

def test_normalize_daily_streak():
    assert normalize_streak(12, "daily") == 12

def test_normalize_weekly_streak():
    assert normalize_streak(4, "weekly") == 28

def test_normalize_zero_streak():
    assert normalize_streak(0, "weekly") == 0

def test_normalize_invalid_periodicity():
    with pytest.raises(ValueError):
        normalize_streak(4, "monthly")

def test_individual_daily_streak():
    habit = Habit("Reading", "daily")

    habit.completions = [
        datetime(2026, 11, 1),
        datetime(2026, 11, 2),
        datetime(2026, 11, 3)
    ]

    assert get_habit_longest_streak(habit) == 3

def test_individual_weekly_streak():
    habit = Habit("Shopping", "weekly")

    habit.completions = [
        datetime(2026, 11, 1),
        datetime(2026, 11, 8),
        datetime(2026, 11, 15)
    ]

    assert get_habit_longest_streak(habit) == 3

def test_individual_empty_streak():
    habit = Habit("Reading", "daily")
    assert get_habit_longest_streak(habit) == 0

def test_individual_invalid_periodicity():
    habit = Habit("Reading", "monthly")

    with pytest.raises(ValueError):
        get_habit_longest_streak(habit)

def test_overall_weekly_habit_wins():
    reading = Habit("Reading", "daily")
    shopping = Habit("Shopping", "weekly")

    reading.completions = [
        datetime(2026, 11, 1),
        datetime(2026, 11, 2),
        datetime(2026, 11, 3)
    ]

    shopping.completions = [
        datetime(2026, 11, 1),
        datetime(2026, 11, 8)
    ]

    result = get_overall_longest_streak([reading, shopping])

    assert result == [(shopping, 2)]


def test_overall_daily_habit_wins():
    reading = Habit("Reading", "daily")
    shopping = Habit("Shopping", "weekly")

    reading.completions = [
        datetime(2026, 11, day)
        for day in range(1, 9)
    ]

    shopping.completions = [
        datetime(2026, 11, 1)
    ]

    result = get_overall_longest_streak([reading, shopping])

    assert result == [(reading, 8)]


def test_overall_tied_streaks():
    reading = Habit("Reading", "daily")
    shopping = Habit("Shopping", "weekly")

    reading.completions = [
        datetime(2026, 11, day)
        for day in range(1, 8)
    ]

    shopping.completions = [
        datetime(2026, 11, 1)
    ]

    result = get_overall_longest_streak([reading, shopping])

    assert result == [(reading, 7), (shopping, 1)]


def test_overall_no_habits():
    assert get_overall_longest_streak([]) == []


def test_overall_no_completions():
    habits = [
        Habit("Reading", "daily"),
        Habit("Shopping", "weekly")
    ]

    assert get_overall_longest_streak(habits) == []


def test_overall_replaces_previous_winners():
    reading = Habit("Reading", "daily")
    exercise = Habit("Exercise", "daily")
    shopping = Habit("Shopping", "weekly")

    reading.completions = [
        datetime(2026, 11, 1)
    ]

    exercise.completions = [
        datetime(2026, 11, 1)
    ]

    shopping.completions = [
        datetime(2026, 11, 1),
        datetime(2026, 11, 8)
    ]

    result = get_overall_longest_streak(
        [reading, exercise, shopping]
    )

    assert result == [(shopping, 2)]

def test_get_all_habits():
    habits = [
        Habit("Reading", "daily"),
        Habit("Shopping", "weekly")
    ]

    assert get_all_habits(habits) == habits


def test_get_all_habits_empty():
    assert get_all_habits([]) == []


def test_get_all_habits_does_not_modify_original():
    habits = [
        Habit("Reading", "daily"),
        Habit("Shopping", "weekly")
    ]

    result = get_all_habits(habits)
    result.clear()

    assert len(habits) == 2
