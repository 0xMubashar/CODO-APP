# Smart To-Do List App 📝
# Author: Mubashar Ali

tasks = []

def show_menu():
    print("\n🧠 SMART TO-DO LIST")
    print("1️⃣  Add Task")
    print("2️⃣  View All Tasks")
    print("3️⃣  Delete Task")
    print("4️⃣  Mark Task as Done")
    print("5️⃣  Exit")

def show_tasks():
    if not tasks:
        print("📭 No tasks found!")
    else:
        print("\n📋 Your Tasks:")
        for i, task in enumerate(tasks, start=1):
            status = "✅" if task['done'] else "❌"
            print(f"{i}. {task['title']}  {status}")

while True:
    show_menu()
    choice = input("👉 Enter your choice (1-5): ")

    if choice == '1':
        title = input("🆕 Enter task name: ")
        tasks.append({'title': title, 'done': False})
        print(f"✅ Added: {title}")

    elif choice == '2':
        show_tasks()

    elif choice == '3':
        show_tasks()
        if tasks:
            index = int(input("Enter task number to delete: ")) - 1
            if 0 <= index < len(tasks):
                removed = tasks.pop(index)
                print(f"🗑️ Deleted: {removed['title']}")
            else:
                print("⚠️ Invalid number!")

    elif choice == '4':
        show_tasks()
        if tasks:
            index = int(input("Enter task number to mark done: ")) - 1
            if 0 <= index < len(tasks):
                tasks[index]['done'] = True
                print(f"🏁 Task marked done: {tasks[index]['title']}")
            else:
                print("⚠️ Invalid number!")

    elif choice == '5':
        print("👋 Goodbye! Thanks for using Smart To-Do List.")
        break

    else:
        print("❌ Invalid choice, please try again!")
