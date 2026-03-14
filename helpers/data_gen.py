import random
import string
from faker import Faker


def generate_random_string(length):

    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters)
                            for i in range(length))
    return random_string


def create_email():

    fake = Faker()
    return fake.email()


def create_password():

    fake = Faker()
    return fake.password()
