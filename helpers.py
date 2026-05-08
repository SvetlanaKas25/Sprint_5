from faker import Faker

faker = Faker()

def generate_random_credentials():
    email = faker.email()
    password = faker.password(length=10, special_chars=True, digits=True)
    return email, password

def generate_invalid_password():
    email = faker.email()
    invalid_password = faker.password(length=5, special_chars=True, digits=True)
    return email, invalid_password

