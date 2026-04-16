from helper import *
import random


def generate_password():

    all_chars = all_letters + symbols + numbers

    length = random.randint(8,32)

    password = ""

    for i in range(length):
        password += random.choice(all_chars)

    return password




def check_pass(password, email=""):

    if len(password) < 8 or len(password) > 32:
        raise ValueError("Password must be 8–32 characters long")

    has_letter = any(c.isalpha() for c in password)
    has_number = any(c.isdigit() for c in password)
    has_symbol = any(c in symbols for c in password)

    if sum([has_letter, has_number, has_symbol]) < 2:
        raise ValueError("Password must contain at least two of: letters, numbers, symbols")


    for i in range(len(password)-2):
        if password[i] == password[i+1] == password[i+2]:
            raise ValueError("No more than 2 identical characters allowed")
            

    for i in range(len(password)-2):

        if (ord(password[i+1]) - ord(password[i]) == 1 and
            ord(password[i+2]) - ord(password[i+1]) == 1):

            raise ValueError("Consecutive characters like abc or 123 not allowed")
            

    
    if email:
        username = email.split("@")[0]
        if username.lower() in password.lower():
            raise ValueError("Password cannot contain username")


    common = ["password","password1","123456","admin","qwerty"]

    if password.lower() in common:
        raise ValueError("Password is too common")




