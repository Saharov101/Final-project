from pomodoro.manager import PomodoroManager
from pomodoro.utils import ask_int


def print_menu():
    print("\n===== POMODORO PHONE ACCESS TIMER =====")
    print("1. Create new Pomodoro plan")
    print("2. Load saved progress")
    print("3. Show current plan")
    print("4. Run next slot")
    print("5. Show statistics")
    print("6. Show completed history")
    print("7. Save progress")
    print("0. Exit")


def create_plan_from_user(manager):
    print("\nPress Enter to use default values.")
    focus = ask_int("Focus minutes [25]: ", 25)
    short_break = ask_int("Short break minutes [5]: ", 5)
    phone = ask_int("Phone access minutes [10]: ", 10)
    rounds = ask_int("Number of focus rounds [4]: ", 4)
    phone_every = ask_int("Give phone access every N focus slots [2]: ", 2)

    manager.create_plan(
        focus_minutes=focus,
        short_break_minutes=short_break,
        phone_minutes=phone,
        rounds=rounds,
        phone_access_every=phone_every,
    )
    manager.save_progress()
    print("New Pomodoro plan created and saved.")


def main():
    manager = PomodoroManager()

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            create_plan_from_user(manager)
        elif choice == "2":
            manager.load_progress()
            print("Progress loaded.")
        elif choice == "3":
            manager.show_plan()
        elif choice == "4":
            manager.run_next_slot()
        elif choice == "5":
            stats = manager.get_statistics()
            print(stats)
        elif choice == "6":
            manager.show_completed_history()
        elif choice == "7":
            manager.save_progress()
            print("Progress saved.")
        elif choice == "0":
            manager.save_progress()
            print("Goodbye! Progress saved.")
            break
        else:
            print("Invalid choice. Please choose a menu number.")


if __name__ == "__main__":
    main()