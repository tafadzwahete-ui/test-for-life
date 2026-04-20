# pasword guessing

correct_password = "Brainybots"

while True:
    password = input("Enter password: ")
    
    if password == correct_password:
        print("Access granted!")
        break
    else:
        print("Wrong password, try again.")