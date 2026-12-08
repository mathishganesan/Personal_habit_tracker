import time
import habit_manager
import reports
import storage
import utils


def display_menu():
    utils.print_header("PERSONAL HABIT TRACKER")
    print("1. Add Habit")
    print("2. View All Habits")
    print("3. Mark Habit as Completed")
    print("4. Daily Progress")
    print("5. Habit Streaks")
    print("6. Completion History")
    print("7. Delete Habit")
    print("8. Weekly Report")
    print("9. Exit")


def exit_application(habits):
    storage.save_habits(habits)
    print("\nSaving your habit data...")
    time.sleep(0.3)
    print("Goodbye! Keep building good habits.")


def main():
    habits = storage.load_habits()
    print(f"Welcome! Loaded {len(habits)} habit(s) from storage.")

    while True:
        display_menu()
        choice = utils.get_menu_choice("\nEnter your choice (1-9): ", 1, 9)

        if choice == 1:
            habit_manager.add_habit(habits)
        elif choice == 2:
            habit_manager.view_all_habits(habits)
        elif choice == 3:
            habit_manager.mark_habit_completed(habits)
        elif choice == 4:
            reports.show_daily_progress(habits)
        elif choice == 5:
            reports.show_habit_streaks(habits)
        elif choice == 6:
            habit_manager.view_completion_history(habits)
        elif choice == 7:
            habit_manager.delete_habit(habits)
        elif choice == 8:
            reports.show_weekly_report(habits)
        elif choice == 9:
            exit_application(habits)
            break

        utils.pause()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nApplication closed safely.")