from termcolors import Bcolors
import utils
import user_email

username = None
serverHost = None


def main():
    print("\n📬 Quantum Secure Email Client\n")

    print("""
Available Commands:
- create-account / register
- login
- compose
- list-emails
- clear-inbox
- connect
- help
- exit
""")

    while True:
        uinp = input(Bcolors.BOLDPURPLE + "> " + Bcolors.ENDC)
        handle_command(uinp)


def handle_command(uinp):
    global username, serverHost

    uinp = uinp.strip().lower()

    if uinp == "help":
        utils.help()

    elif uinp in ["create-account", "register"]:
        utils.create_account(None)

    elif uinp == "sync":
        if username:
            user_email.sync_emails(username, serverHost)
        else:
            print(Bcolors.ERROR + "⚠️ Please login first" + Bcolors.ENDC)

    elif uinp == "list-emails":
        if username:
            print("\n📥 Inbox:\n")
            user_email.show_emails(username)
        else:
            print(Bcolors.ERROR + "⚠️ Please login first" + Bcolors.ENDC)

    elif uinp == "connect":
        serverHost = input("Enter server host (or press Enter for local): ")
        print("✅ Connected")

    elif uinp == "compose":
        if username:
            print("\n✉️ Compose Email")
            user_email.create_and_send_email(username, serverHost)
            print("✅ Email sent (stored securely)")
        else:
            print(Bcolors.ERROR + "⚠️ Please login first" + Bcolors.ENDC)

    elif uinp == "login":
        while True:
            login_username = input("Enter the username: ")
            if utils.handle_login(login_username):
                username = login_username
                print("✅ Login successful")
                break
            else:
                print(Bcolors.ERROR + "❌ Account not found" + Bcolors.ENDC)

    elif uinp == "clear-inbox":
        if username:
            user_email.clearInbox(username, serverHost)
            print("🗑️ Inbox cleared")
        else:
            print(Bcolors.ERROR + "⚠️ Please login first" + Bcolors.ENDC)

    elif uinp == "exit":
        print("👋 Bye!")
        exit(0)

    else:
        print(Bcolors.ERROR + "❌ Invalid command" + Bcolors.ENDC)


if __name__ == "__main__":
    main()