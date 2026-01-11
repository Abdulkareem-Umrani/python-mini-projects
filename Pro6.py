class Task:
    def __init__(self, title):
        self.title = title
        self.completed = False  

    def mark_complete(self):
        self.completed = True
        print(f"Task '{self.title}' is now marked as complete.")

# Example usage:
my_task = Task("Buy groceries")
print(f"Is it done? {my_task.completed}")

my_task.mark_complete()
print(f"Is it done now? {my_task.completed}")
