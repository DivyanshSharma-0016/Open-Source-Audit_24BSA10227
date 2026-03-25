from system_info import show_system_info
from log_analyzer import analyze_log

def menu():
    while True:
        print("\n===== OPEN SOURCE TOOL =====")
        print("1. Show System Info")
        print("2. Analyze Log File")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            show_system_info()

        elif choice == "2":
            file = input("Enter log file name: ")
            analyze_log(file)

        elif choice == "3":
            print("Exiting...")
            break

        else:
            print("Invalid choice")

menu()