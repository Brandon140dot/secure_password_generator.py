# secure_password_generator.py
import random
import string


def get_password_length():
    while True:
        try:
            length = int(input("Enter password length (9-14 characters): "))
            
            if 9 <= length <= 14:
                return length
            else:
                print("Length must be between 9 and 14.")
        
        except ValueError:
            print("Please enter a valid number.")



def generate_password(length):

    
    uppercase_letters = list(string.ascii_uppercase)
    lowercase_letters = list(string.ascii_lowercase)
    numbers = list(string.digits)
    symbols = list("!@#$%^&*()_+")

    
    password = []
    password.append(random.choice(uppercase_letters))
    password.append(random.choice(lowercase_letters))
    password.append(random.choice(numbers))
    password.append(random.choice(symbols))

    
    all_characters = uppercase_letters + lowercase_letters + numbers + symbols

    
    while len(password) < length:
        password.append(random.choice(all_characters))

    
    random.shuffle(password)

    
    return "".join(password)



print("Secure Password Generator 🔐")

length = get_password_length()  
new_password = generate_password(length)  

print("Your secure password is:", new_password)
