import random
import string

passwords = {}
try:
    with open('passwords.txt', 'r') as f:
        for line in f:
            web, pwd = line.strip().split(':')
            passwords[web] = pwd
except FileNotFoundError:
    pass
def generate_password():
    chars = string.ascii_letters + string.digits + '!@#$%&*'
    password = ''.join(random.choice(chars) for _ in range(8))
    return password
while True:
    print("\nPassword Manager")
    print("1. Save a new password")
    print("2. Generate a new password")
    print("3. Retrieve a password")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == '1':
        web = input("Enter the website name: ")
        pwd = input("Enter the password: ")
        passwords[web] = pwd
        with open('passwords.txt', 'a') as f:
            f.write(f"{web}:{pwd}\n")
        print(f"Password for {web} saved successfully.")
    elif choice == '2':
        website = input("Enter the website name: ")
        password = generate_password()
        passwords[website] = password
        with open('passwords.txt', 'a') as f:
            f.write(f"{website}:{password}\n")
        print(f"Generated password for {website}: {password}")
    elif choice == '3':
        website = input("Enter the website name: ")
        if website in passwords:
            print(f"Password for {website}: {passwords[website]}")
        else:
            print(f"No password found for {website}.")
    elif choice == '4':
        break
    else:
        print("Invalid choice. Please try again.")