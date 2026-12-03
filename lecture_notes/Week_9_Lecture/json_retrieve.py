import json
# Load the username, if it has been stored previously 
# prompt for the username and store it

filename = 'username.json'
try:
    with open(filename) as f:
        username = json.load(f)
except FileNotFoundError:
    username = input("What is your name? ")
    with open(filename, 'w') as f:
        json.dump(username, f)
        print(f"You will be remembered next time, {username.title()}!")
else:
    print(f"Welcome back, {username.title()}!")
