import os

# =========================
# LOAD SAVED TASKS
# =========================

tasks = []

if os.path.exists("tasks.txt"):
    with open("tasks.txt", "r", encoding="utf-8") as file:
        for line in file:
            tasks.append(line.strip())


while True:

    print("\n" + "=" * 35)
    print("      📌 MAIN MENU - TO DO LIST")
    print("=" * 35)
    print("  [1] 📋 View Tasks")
    print("  [2] ➕ Add Task")
    print("  [3] ❌ Delete Task")
    print("  [4] 🚪 Exit")
    print("=" * 35)

    choice = input("\n👉 Choose an option (1-4): ")


    # =========================
    # VIEW TASKS
    # =========================

    if choice == "1":

        print("\n📋 YOUR CURRENT TASKS:")
        print("-" * 35)

        if len(tasks) == 0:
            print("⚠️ Your task list is empty right now!")

        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

        print("-" * 35)


    # =========================
    # ADD TASK
    # =========================

    elif choice == "2":

        new_task = input("\n✏️ Enter new task: ")

        if new_task.strip():

            tasks.append(new_task)

            # حفظ المهمة
            with open("tasks.txt", "w", encoding="utf-8") as file:
                for task in tasks:
                    file.write(task + "\n")

            print(f"\n✅ SUCCESS: Task '{new_task}' added!")

        else:
            print("\n⚠️ Task cannot be empty!")


    # =========================
    # DELETE TASK
    # =========================

    elif choice == "3":

        if len(tasks) == 0:

            print("\n⚠️ No tasks available to delete!")

        else:

            print("\n📋 SELECT A TASK TO DELETE:")
            print("-" * 35)

            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

            print("-" * 35)

            try:

                task_number = int(
                    input("\n🗑️ Enter task number to delete: ")
                )

                if 1 <= task_number <= len(tasks):

                    removed_task = tasks.pop(task_number - 1)

                    # تحديث الملف بعد الحذف
                    with open("tasks.txt", "w", encoding="utf-8") as file:
                        for task in tasks:
                            file.write(task + "\n")

                    print(
                        f"\n✅ SUCCESS: Task '{removed_task}' deleted!"
                    )

                else:
                    print("\n⚠️ Invalid task number!")

            except ValueError:

                print("\n⚠️ Please enter a valid number!")


    # =========================
    # EXIT
    # =========================

    elif choice == "4":

        print("\n👋 Goodbye! Your tasks have been saved.")

        break


    # =========================
    # WRONG OPTION
    # =========================

    else:

        print(
            "\n⚠️ Invalid option! Please enter 1, 2, 3, or 4."
        )