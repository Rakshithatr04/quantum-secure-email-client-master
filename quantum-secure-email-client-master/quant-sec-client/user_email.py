import sqlite3
from termcolors import Bcolors


def create_table(username):
    conn = sqlite3.connect("emails.db")
    cur = conn.cursor()

    cur.execute(f"""
        CREATE TABLE IF NOT EXISTS {username} (
            sender TEXT,
            receiver TEXT,
            message TEXT
        )
    """)

    conn.commit()
    conn.close()


def create_and_send_email(username, serverHost=None):
    if username is None:
        print("⚠️ You need to login first")
        return

    receiver = input("Enter receiver username: ")
    message = input("Enter message: ")

    conn = sqlite3.connect("emails.db")
    cur = conn.cursor()

    try:
        cur.execute(f"""
            INSERT INTO {receiver} (sender, receiver, message)
            VALUES (?, ?, ?)
        """, (username, receiver, message))

        conn.commit()
        print("✅ Email sent successfully")

    except:
        print(Bcolors.ERROR + "❌ Receiver does not exist" + Bcolors.ENDC)

    conn.close()


def show_emails(username):
    if username is None:
        print("⚠️ You need to login first")
        return

    conn = sqlite3.connect("emails.db")
    cur = conn.cursor()

    try:
        cur.execute(f"SELECT * FROM {username}")
        emails = cur.fetchall()

        if not emails:
            print("📭 Inbox is empty")

        for mail in emails:
            print("----------------------------------")
            print(f"From   : {mail[0]}")
            print(f"To     : {mail[1]}")
            print(f"Message: {mail[2]}")
            print("----------------------------------")

    except:
        print(Bcolors.ERROR + "❌ No inbox found" + Bcolors.ENDC)

    conn.close()


def clearInbox(username, serverHost=None):
    if username is None:
        print("⚠️ You need to login first")
        return

    conn = sqlite3.connect("emails.db")
    cur = conn.cursor()

    try:
        cur.execute(f"DELETE FROM {username}")
        conn.commit()
        print("🗑️ Inbox cleared")

    except:
        print(Bcolors.ERROR + "❌ Error clearing inbox" + Bcolors.ENDC)

    conn.close()


def sync_emails(username, serverHost=None):
    print("ℹ️ Sync disabled (running in local mode)")