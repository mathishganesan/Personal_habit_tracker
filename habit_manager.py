import storage
import utils


CONFIRM_YES = ("y", "yes")


def add_habit(habits):
    utils.print_header("ADD NEW HABIT")
    habit_name = input("Enter new habit name: ").strip()

    if not habit_name:
        print("Habit name cannot be empty.")
        return

    if utils.find_habit_by_name(habits, habit_name) is not None:
        print(f"The habit '{habit_name}' already exists.")
        return

    new_habit = {
        "name": habit_name,
        "created_date": utils.get_today_date(),
        "completed_dates": []
    }
    habits.append(new_habit)

    if storage.save_habits(habits):
        print(f"Habit '{habit_name}' added successfully on {new_habit['created_date']}.")


def view_all_habits(habits):
    utils.print_header("ALL HABITS")

    if not habits:
        print("No habits found. Choose 'Add Habit' to create one.")
        return

    today = utils.get_today_date()
    print(f"Today's Date: {today}\n")

    for index, habit in enumerate(habits, start=1):
        if today in habit["completed_dates"]:
            status = "Completed"
        else:
            status = "Pending"

        print(f"{index}. {habit['name']} | Created: {habit['created_date']} | Today: {status}")


def mark_habit_completed(habits):
    utils.print_header("MARK HABIT AS COMPLETED")
    selected_habit = utils.get_habit_selection(habits, "mark as completed")

    if selected_habit is None:
        return

    today = utils.get_today_date()

    if today in selected_habit["completed_dates"]:
        print(f"'{selected_habit['name']}' is already marked as completed for today ({today}).")
        return

    selected_habit["completed_dates"].append(today)
    selected_habit["completed_dates"].sort()

    if storage.save_habits(habits):
        print(f"Great job! '{selected_habit['name']}' marked as completed for {today}.")


def view_completion_history(habits):
    utils.print_header("COMPLETION HISTORY")
    selected_habit = utils.get_habit_selection(habits, "view history")

    if selected_habit is None:
        return

    completed_dates = selected_habit["completed_dates"]
    print(f"\nHabit: {selected_habit['name']}")
    print(f"Created On: {selected_habit['created_date']}")
    print(f"Total Completions: {len(completed_dates)}")

    if not completed_dates:
        print("No completion dates recorded yet.")
        return

    print("\nCompleted Dates:")
    for date_str in completed_dates:
        day_name = utils.get_day_name(date_str)
        print(f"  - {date_str} ({day_name})")


def delete_habit(habits):
    utils.print_header("DELETE HABIT")
    selected_habit = utils.get_habit_selection(habits, "delete")

    if selected_habit is None:
        return

    confirmation = input(
        f"Are you sure you want to delete '{selected_habit['name']}'? (y/n): "
    ).strip().lower()

    if confirmation in CONFIRM_YES:
        habits.remove(selected_habit)
        if storage.save_habits(habits):
            print(f"Habit '{selected_habit['name']}' has been deleted.")
    else:
        print("Deletion cancelled. Habit was kept.")