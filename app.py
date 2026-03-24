
def welcome():
    print("Welcome to Task Manager App (All Features)")

def add_numbers(a, b):
    return a + b

if __name__ == "__main__":
    welcome()
    print(add_numbers(2, 3))

<<<<<<< HEAD
<<<<<<< HEAD
def login(username, password):
    if username == "admin" and password == "1234":
        return "Login successful"
    return "Invalid credentials"
=======
tasks = []

def add_task(task):
    tasks.append(task)
    return f"Task '{task}' added"

def view_tasks():
    return tasks
>>>>>>> feature/task-management
=======
def send_notification(message):
    return f"Notification: {message}"
>>>>>>> feature/notifications
