import os
import json
import base64
from crypto.crystal.kyber import Kyber512
import user_email
from termcolors import Bcolors


def help():
    with open("help.txt", "r") as f:
        print(f.read())


def create_account(serverHost=None):
    # ✅ Local mode (NO SERVER REQUIRED)

    print("\n📝 Create Account")

    # Generate Kyber key pair
    (public_key, private_key) = Kyber512.keygen()

    name = input("Enter your name: ")
    username = input("Enter username: ")

    # Password input
    while True:
        pswd = input("Enter password: ")
        cnf_pswd = input("Confirm password: ")
        if pswd == cnf_pswd:
            break
        else:
            print(Bcolors.ERROR + "Passwords do not match" + Bcolors.ENDC)

    # Create folder
    parent_dir = os.path.expanduser("~")
    path = os.path.join(parent_dir, "quantsec")

    if not os.path.exists(path):
        os.mkdir(path)

    # Save user data locally
    user_data = {
        "Name": name,
        "UserName": username,
        "Kyber Public Key": base64.b64encode(public_key).decode(),
        "Kyber Private Key": base64.b64encode(private_key).decode(),
        "Password": pswd,
    }

    with open(os.path.join(path, f"{username}.json"), "w") as f:
        json.dump(user_data, f, indent=4)

    # Create local inbox DB
    user_email.create_table(username)

    print("✅ Account created successfully (local mode)")


def handle_login(username):
    parent_dir = os.path.expanduser("~")
    path = os.path.join(parent_dir, "quantsec")

    if not os.path.exists(path):
        return False

    for _, _, files in os.walk(path):
        if username + ".json" in files:
            return True

    return False