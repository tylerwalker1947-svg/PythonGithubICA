# Tyler Walker, 000945034
# Ask the user for their username and password
username = input("Enter username: ")
password = input("Enter password: ")
# The correct login details to check against
correctUsername = "student"
correctPassword = "python123"
# Check if both username and password match
if username == correctUsername and password == correctPassword:
    print("Login Successful")
# Both correct
else:
    print("Access Denied")
# Something was wrong
