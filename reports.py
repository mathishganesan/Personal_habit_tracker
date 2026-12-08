import datetime
import utils


def calculate_streak(completed_dates):
    if not completed_dates:
        return 0

    completed_set = set(completed_dates)
    today = datetime.date.today()
    yesterday = today - datetime.timedelta(days=1)

    if today.strftime("%Y-%m-%d") in completed_set:
        current_date = today
    elif yesterday.strftime("%Y-%m-%d") in completed_set:
        current_date = yesterday
    else:
        return 0

    streak = 0
    while current_date.strftime("%Y-%m-%d") in completed_set:
        streak += 1
        current_date -= datetime.timedelta(days=1)

    return streak


def show_daily_progress(habits):
    utils.print_header("DAILY PROGRESS")

    if not habits:
        print("No habits found. Add a habit to track daily progress.")
        return

    today = utils.get_today_date()
    completed_habits = []
    pending_habits = []

    for habit in habits:
        if today in habit["completed_dates"]:
            completed_habits.append(habit["name"])
        else:
            pending_habits.append(habit["name"])

    total_habits = len(habits)
    completed_count = len(completed_habits)
    pending_count = len(pending_habits)
    completion_percentage = (completed_count / total_habits) * 100

    print(f"Date: {today}")
    print(f"Total Habits     : {total_habits}")
    print(f"Completed Habits : {completed_count}")
    print(f"Pending Habits   : {pending_count}")
    print(f"Daily Completion : {completion_percentage:.1f}%")

    print("\nCompleted Today:")
    if completed_habits:
        for name in completed_habits:
            print(f"  [x] {name}")
    else:
        print("  None yet.")

    print("\nPending Today:")
    if pending_habits:
        for name in pending_habits:
            print(f"  [ ] {name}")
    else:
        print("  All habits completed for today!")


def show_habit_streaks(habits):
    utils.print_header("HABIT STREAKS")

    if not habits:
        print("No habits found. Add a habit to track streaks.")
        return

    today = utils.get_today_date()

    for index, habit in enumerate(habits, start=1):
        streak = calculate_streak(habit["completed_dates"])
        day_word = "day" if streak == 1 else "days"

        if streak > 0 and today not in habit["completed_dates"]:
            note = " (pending today)"
        else:
            note = ""

        print(f"{index}. {habit['name']}: {streak} {day_word}{note}")


def show_weekly_report(habits):
    utils.print_header("WEEKLY REPORT (LAST 7 DAYS)")

    if not habits:
        print("No habits found. Add a habit to view weekly statistics.")
        return

    last_seven_dates = utils.get_last_n_dates(7)
    total_habits = len(habits)
    total_completions_week = 0

    print(f"Total Tracked Habits: {total_habits}\n")
    print(f"{'Date':<12} {'Day':<5} {'Completed':<12} {'Percentage'}")
    print("-" * 45)

    for date_str in last_seven_dates:
        day_name = utils.get_day_name(date_str)
        day_completed = 0

        for habit in habits:
            if date_str in habit["completed_dates"]:
                day_completed += 1

        total_completions_week += day_completed
        daily_percentage = (day_completed / total_habits) * 100
        completed_label = f"{day_completed}/{total_habits}"

        print(f"{date_str:<12} {day_name:<5} {completed_label:<12} {daily_percentage:>6.1f}%")

    max_possible_completions = total_habits * 7
    weekly_average = (total_completions_week / max_possible_completions) * 100

    print("-" * 45)
    print(f"Total Completed (7 Days) : {total_completions_week}/{max_possible_completions}")
    print(f"Weekly Completion Rate   : {weekly_average:.1f}%")