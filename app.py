
def welcome():
    print("Welcome to Task Manager App")

def add_numbers(a, b):
    return a + b

if __name__ == "__main__":
    welcome()
    print(add_numbers(2, 3))

def login(username, password):
    if username == "admin" and password == "1234":
        return "Login successful"
    return "Invalid credentials"
