import random
def generate_password(length):
    characters = "qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM,./?:;{=+}0123456789!@#$%^&*()"
    password = ""
    for i in range(length):
        password += random.choice(characters)
    return password
length = int(input("Enter how long the password should be: "))
password = generate_password(length)
print("Password generated is:", password)