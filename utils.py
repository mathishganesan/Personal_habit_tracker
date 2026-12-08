import datetime


def get_today_date():
    return datetime.date.today().strftime("%Y-%m-%d")


def get_last_n_dates(days):
    today = datetime.date.today()
    dates = []

    for offset in range(days - 1, -1, -1):
        target_date = today - datetime.timedelta(days=offset)
        dates.append(target_date.strftime("%Y-%m-%d"))

    return dates


def get_day_name(date_str):
    date_obj = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
    return date_obj.strftime("%a")


def print_header(title):
    print("\n" + "=" * 45)
    print(f"  {title}")
    print("=" * 45)


def pause():
    input("\nPress Enter to continue...")


def get_menu_choice(prompt, min_choice, max_choice):
    while True:
        user_input = input(prompt).strip()

        try:
            choice = int(user_input)
        except ValueError:
            print(f"Invalid input. Please enter a number between {min_choice} and {max_choice}.")
            continue

        if min_choice <= choice <= max_choice:
            return choice

        print(f"Please choose a number between {min_choice} and {max_choice}.")


def find_habit_by_name(habits, habit_name):
    target = habit_name.strip().lower()

    for habit in habits:
        if habit["name"].strip().lower() == target:
            return habit

    return None


def get_habit_selection(habits, action_label):
    if not habits:
        print("\nNo habits found. Add a habit first.")
        return None

    print(f"\nSelect a habit to {action_label}:")
    for index, habit in enumerate(habits, start=1):
        print(f"  {index}. {habit['name']}")
    print("  0. Cancel")

    choice = get_menu_choice("Enter habit number: ", 0, len(habits))
    if choice == 0:
        print("Action cancelled.")
        return None

    return habits[choice - 1]