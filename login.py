# Login Page of Project 

print("Welcome to the Login Page")

username = input("Enter your username: ")
password = input("Enter your password: ")

# check if the username and password are correct
if username == "admin" and password == "password":
    print("Login successful!")
else:
    print("Login failed. Please try again.")