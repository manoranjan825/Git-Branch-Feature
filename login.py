#login page of project
print("Welcome to the login page")
username=input("Enter your username")
password=input("Enter your password")
if username=="admin" and password=="password":
    print("login successful")
else:
    print("login failed.please try again.")