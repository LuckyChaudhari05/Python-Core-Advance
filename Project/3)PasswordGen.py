import random
import string

def generate_pass(length):
    character = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(character) for i in range(length))
    return password
print("The generated password is: ", generate_pass(10))

