"""Salon Client Book: a simple CRM for salons.

Clients and their bookings are saved in a SQLite database.
Run `python salon.py --help` to see the commands.
"""
import argparse
import sqlite3
from datetime import date

DB_FILE = "salon.db"


# ---------- Open the database ----------

def connect():
    conn = sqlite3.connect(DB_FILE, autocommit=True)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("""CREATE TABLE IF NOT EXISTS clients (
        id INTEGER PRIMARY KEY,
        name TEXT,
        phone TEXT UNIQUE)""")
    conn.execute("""CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY,
        client_id INTEGER,
        service TEXT,
        day TEXT,
        FOREIGN KEY(client_id) REFERENCES clients(id))""")
    return conn


# ---------- Clients: Create, Read, Update, Delete ----------

def add_client(conn, name, phone):
    row = conn.execute("SELECT id FROM clients WHERE phone = ?",
                       (phone,)).fetchone()
    if row is not None:
        print("This phone number is already saved.")
        return
    conn.execute("INSERT INTO clients(name, phone) VALUES (?, ?)",
                 (name, phone))
    print(f"Added {name}.")


def list_clients(conn):
    rows = conn.execute("SELECT id, name, phone FROM clients").fetchall()
    for client_id, name, phone in rows:
        print(client_id, name, phone)


def update_client(conn, client_id, name, phone):
    cur = conn.execute("UPDATE clients SET name = ?, phone = ? WHERE id = ?",
                       (name, phone, client_id))
    if cur.rowcount == 0:
        print("No client with this id.")
    else:
        print("Client updated.")


def delete_client(conn, client_id):
    conn.execute("DELETE FROM bookings WHERE client_id = ?", (client_id,))
    cur = conn.execute("DELETE FROM clients WHERE id = ?", (client_id,))
    if cur.rowcount == 0:
        print("No client with this id.")
    else:
        print("Client deleted.")


# ---------- Bookings ----------

def book(conn, client_id, service, day):
    row = conn.execute("SELECT name FROM clients WHERE id = ?",
                       (client_id,)).fetchone()
    if row is None:
        print("No client with this id.")
        return
    conn.execute("""INSERT INTO bookings(client_id, service, day)
        VALUES (?, ?, ?)""", (client_id, service, day))
    print(f"Booked {row[0]}: {service} on {day}.")


def history(conn, client_id):
    rows = conn.execute("""
        SELECT clients.name, bookings.day, bookings.service
        FROM clients
        INNER JOIN bookings ON clients.id = bookings.client_id
        WHERE clients.id = ?
        ORDER BY bookings.day""", (client_id,)).fetchall()
    if not rows:
        print("No bookings for this client.")
    for name, day, service in rows:
        print(name, day, service)


# ---------- Input checks ----------

def check_name(text):
    if len(text) < 1 or len(text) > 40:
        raise ValueError
    return text


def check_phone(text):
    if not text.isdigit() or len(text) != 11:
        raise ValueError
    return text


def check_date(text):
    return date.fromisoformat(text).isoformat()


# ---------- Command line ----------

def main():
    parser = argparse.ArgumentParser(description="Salon Client Book")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("add", help="add a client")
    p.add_argument("--name", required=True, type=check_name)
    p.add_argument("--phone", required=True, type=check_phone)

    sub.add_parser("list", help="show all clients")

    p = sub.add_parser("update", help="change a client's name and phone")
    p.add_argument("--id", required=True, type=int)
    p.add_argument("--name", required=True, type=check_name)
    p.add_argument("--phone", required=True, type=check_phone)

    p = sub.add_parser("delete", help="delete a client and their bookings")
    p.add_argument("--id", required=True, type=int)

    p = sub.add_parser("book", help="book a service for a client")
    p.add_argument("--id", required=True, type=int)
    p.add_argument("--service", required=True, type=check_name)
    p.add_argument("--date", required=True, type=check_date, help="YYYY-MM-DD")

    p = sub.add_parser("history", help="show a client's bookings")
    p.add_argument("--id", required=True, type=int)

    args = parser.parse_args()
    try:
        conn = connect()
        if args.command == "add":
            add_client(conn, args.name, args.phone)
        elif args.command == "list":
            list_clients(conn)
        elif args.command == "update":
            update_client(conn, args.id, args.name, args.phone)
        elif args.command == "delete":
            delete_client(conn, args.id)
        elif args.command == "book":
            book(conn, args.id, args.service, args.date)
        elif args.command == "history":
            history(conn, args.id)
        conn.close()
    except sqlite3.Error as error:
        print(f"Database error: {error}")


if __name__ == "__main__":
    main()
