import csv
import os
import pandas as pd
import matplotlib.pyplot as plt

# ====================================================================
# PHASE 1: TASK MANAGEMENT DESIGN & PLANNING
# ====================================================================
FILE_NAME = "tasks.csv"
COLUMNS = ["id", "title", "category", "priority", "hours", "status"]
CATEGORIES = ["Study", "College", "Personal"]
PRIORITIES = ["High", "Medium", "Low"]

def phase1_setup():
    if not os.path.exists(FILE_NAME):
        file = open(FILE_NAME, "w", newline="")
        writer = csv.writer(file)
        writer.writerow(COLUMNS)
        file.close()

# ====================================================================
# PHASE 2: TASK IMPLEMENTATION & FILE STORAGE
# ====================================================================
def add_task():
    phase1_setup()
    title = input("Enter task name: ").strip()
    if title == "":
        print("Error: Task name cannot be empty!")
        return

    category = input("Enter category (Study / College / Personal): ").strip().capitalize()
    if category not in CATEGORIES:
        print("Error: Choose Study, College, or Personal.")
        return

    priority = input("Enter priority (High / Medium / Low): ").strip().capitalize()
    if priority not in PRIORITIES:
        print("Error: Choose High, Medium, or Low.")
        return

    try:
        hours = float(input("Enter estimated hours (0.5 to 24): "))
        if hours <= 0 or hours > 24:
            print("Error: Hours must be between 0.5 and 24!")
            return
    except ValueError:
        print("Error: Please enter a valid number for hours.")
        return

    file = open(FILE_NAME, "r")
    rows = list(csv.reader(file))
    file.close()
    new_id = len(rows)

    file = open(FILE_NAME, "a", newline="")
    writer = csv.writer(file)
    writer.writerow([new_id, title, category, priority, hours, "Pending"])
    file.close()
    print("Task added successfully!")

def view_tasks():
    phase1_setup()
    file = open(FILE_NAME, "r")
    rows = list(csv.reader(file))
    file.close()

    if len(rows) <= 1:
        print("No tasks found.")
        return

    print("\n--- ALL TASKS ---")
    for row in rows[1:]:
        print(f"ID: {row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} hrs | [{row[5]}]")

def search_task():
    phase1_setup()
    keyword = input("Enter keyword to search (title or category): ").strip().lower()
    if keyword == "":
        print("Error: Search keyword cannot be empty!")
        return

    file = open(FILE_NAME, "r")
    rows = list(csv.reader(file))
    file.close()

    print("\n--- SEARCH RESULTS ---")
    found = False
    for row in rows[1:]:
        if keyword in row[1].lower() or keyword in row[2].lower():
            print(f"ID: {row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} hrs | [{row[5]}]")
            found = True
    if not found:
        print("No matching task found.")

def complete_task():
    phase1_setup()
    tid = input("Enter Task ID to mark as Completed: ").strip()
    if not tid.isdigit():
        print("Error: Task ID must be a valid number!")
        return

    file = open(FILE_NAME, "r")
    rows = list(csv.reader(file))
    file.close()

    updated = False
    for row in rows[1:]:
        if row[0] == tid:
            row[5] = "Completed"
            updated = True

    if updated:
        file = open(FILE_NAME, "w", newline="")
        writer = csv.writer(file)
        writer.writerows(rows)
        file.close()
        print("Task marked as Completed!")
    else:
        print("Task ID not found.")

def delete_task():
    phase1_setup()
    tid = input("Enter Task ID to delete: ").strip()
    if not tid.isdigit():
        print("Error: Task ID must be a valid number!")
        return

    file = open(FILE_NAME, "r")
    rows = list(csv.reader(file))
    file.close()

    new_rows = [rows[0]]
    deleted = False
    for row in rows[1:]:
        if row[0] == tid:
            deleted = True
        else:
            new_rows.append(row)

    if deleted:
        file = open(FILE_NAME, "w", newline="")
        writer = csv.writer(file)
        writer.writerows(new_rows)
        file.close()
        print("Task deleted successfully!")
    else:
        print("Task ID not found.")

# ====================================================================
# PHASE 3: PRODUCTIVITY ANALYSIS & VISUALIZATION
# ====================================================================
def show_analytics():
    phase1_setup()
    df = pd.read_csv(FILE_NAME)

    if len(df) == 0:
        print("No tasks available to analyze! Add some tasks first.")
        return

    total_tasks = len(df)
    completed_tasks = len(df[df["status"] == "Completed"])
    pending_tasks = len(df[df["status"] == "Pending"])
    total_hours = df["hours"].sum()
    completion_rate = (completed_tasks / total_tasks) * 100

    print("\n=== PRODUCTIVITY SUMMARY ===")
    print("Total Tasks      :", total_tasks)
    print("Completed Tasks  :", completed_tasks)
    print("Pending Tasks    :", pending_tasks)
    print(f"Completion Rate  : {completion_rate:.1f}%")
    print("Total Hours      :", total_hours, "hrs")

    category_hours = df.groupby("category")["hours"].sum()
    category_hours.plot(kind="bar", color=["skyblue", "orange", "lightgreen"])
    plt.title("Total Study & Work Hours by Category")
    plt.xlabel("Category")
    plt.ylabel("Total Hours")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("category_chart.png")
    plt.close()

    status_counts = df["status"].value_counts()
    status_counts.plot(kind="pie", autopct="%1.1f%%", colors=["#66b3ff", "#ff9999"])
    plt.title("Task Completion Status")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("status_chart.png")
    plt.close()

    print("\nCharts saved successfully as 'category_chart.png' and 'status_chart.png'!")

# ====================================================================
# PHASE 4: MAIN APPLICATION LOOP & EXCEPTION HANDLING
# ====================================================================
def main():
    while True:
        print("\n====================================")
        print("  STUDENT PRODUCTIVITY MANAGER      ")
        print("====================================")
        print("1. Add New Task")
        print("2. View All Tasks")
        print("3. Search Task")
        print("4. Mark Task as Completed")
        print("5. Delete Task")
        print("6. View Analytics & Generate Charts")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        try:
            if choice == "1":
                add_task()
            elif choice == "2":
                view_tasks()
            elif choice == "3":
                search_task()
            elif choice == "4":
                complete_task()
            elif choice == "5":
                delete_task()
            elif choice == "6":
                show_analytics()
            elif choice == "7":
                print("Exiting program. Goodbye!")
                break
            else:
                print("Invalid choice! Please enter a number from 1 to 7.")

        except PermissionError:
            print("File Error: Please close 'tasks.csv' in Excel before updating tasks!")
        except Exception as e:
            print("Unexpected Error:", e)

if __name__ == "__main__":
    main()