
def welcome():
    print("Welcome to Task Manager App")

def add_numbers(a, b):
    return a + b

if __name__ == "__main__":
    welcome()
    print(add_numbers(2, 3))

tasks = []

def add_task(task):
    tasks.append(task)
    return f"Task '{task}' added"

def view_tasks():
    return tasks
