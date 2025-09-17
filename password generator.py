
import random
import string

def generate_password(length):
    
    characters = string.ascii_letters + string.digits + string.punctuation
    
    password = ''.join(random.choice(characters) for _ in range(length))
    return password


print(" Password Generator :")
length = int(input("Enter password length: "))
if length < 6:
    print("Password length should be at least 6 characters for better security.")
else:
    print("Generated Password:", generate_password(length))