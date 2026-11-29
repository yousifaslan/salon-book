# Salon Client Book

**COE203 Advanced Programming with Python · Project 3 (Database App) · Group Pypeople**

A **simple CRM for salons and barber shops**. It saves **clients** and their **bookings** in a **SQLite database**,
so the data stays saved after the program closes (persistent storage). It supports all four **CRUD** operations.

## The problem it solves
Many small salons write their clients in a notebook. Pages get lost, it is hard to find a phone number,
and nobody remembers what a client booked before. This app keeps every client and every booking in one
database file, `salon.db`.

## Data model
Two tables, linked by the client's id:
```
clients                          bookings
--------                         --------
id     (PRIMARY KEY)  <────────  client_id  (FOREIGN KEY)
name                             id         (PRIMARY KEY)
phone  (UNIQUE)                  service
                                 day
```
- One client can have **many** bookings (one-to-many).
- `client_id` is a **FOREIGN KEY**: a booking must belong to a real client.
- `phone` is **UNIQUE**: the same number can't be saved twice.

## Why SQLite?
- The data is saved in one file (`salon.db`), so it stays after the program closes.
- No server to install: `sqlite3` is part of Python.
- It is the right size for one salon computer.

## Project structure
```
salon-book/
├── salon.py          # The whole app: tables, CRUD functions, bookings, input checks, command line
├── contributions/    # One file per team member
└── README.md         # This file
```
`salon.db` is created the first time you run the app (it is not in the repo).

## Setup
Python **3.12 or newer**. Nothing to install: `sqlite3` comes with Python.

## Usage
| Command | CRUD | Example |
|---|---|---|
| `add` | Create | `python salon.py add --name "Lina Kaya" --phone 05550000001` |
| `list` | Read | `python salon.py list` |
| `update` | Update | `python salon.py update --id 1 --name "Lina K." --phone 05550000009` |
| `delete` | Delete | `python salon.py delete --id 1` |
| `book` | Create (booking) | `python salon.py book --id 1 --service Haircut --date 2026-12-03` |
| `history` | Read (JOIN) | `python salon.py history --id 1` |

`python salon.py --help` shows all commands.

## Live demo
```bash
python salon.py add --name "Lina Kaya" --phone 05550000001
python salon.py add --name "Omar Demir" --phone 05550000002
python salon.py list
python salon.py book --id 1 --service Haircut --date 2026-12-03
python salon.py history --id 1
python salon.py update --id 2 --name "Omar D." --phone 05550000003
python salon.py delete --id 2
python salon.py add --name "x'); DROP TABLE clients;--" --phone 05559998888   # saved as normal text
```

## Example session
```
$ python salon.py add --name "Lina Kaya" --phone 05550000001
Added Lina Kaya.
$ python salon.py book --id 1 --service Haircut --date 2026-12-03
Booked Lina Kaya: Haircut on 2026-12-03.
$ python salon.py history --id 1
Lina Kaya 2026-12-03 Haircut
```

## Robustness
| Bad input | What happens |
|---|---|
| A name with SQL in it (`x'); DROP TABLE clients;--`) | Saved as normal text, because every value goes in with `?` placeholders, so values never become SQL (Week 9) |
| Phone that is not 11 digits | Rejected |
| Empty or very long name (over 40 characters) | Rejected |
| Date that is not a real `YYYY-MM-DD` date | Rejected |
| `--id` that is not a number | Rejected |
| Same phone twice | "This phone number is already saved." |
| An id that doesn't exist | "No client with this id." |
| Damaged `salon.db` file | "Database error: file is not a database" (no crash) |

## Troubleshooting
| Message | What to do |
|---|---|
| `TypeError: 'autocommit' is an invalid keyword` | Your Python is older than 3.12. Install Python 3.12 or newer |
| `Database error: file is not a database` | `salon.db` is damaged. Delete it to start again |
| `This phone number is already saved.` | Use `list` to find that client's id |
| `No client with this id.` | Use `list` to see the right id |

## Limitations and next steps
- SQLite is one file on one computer. A salon with several branches would need a server database such as PostgreSQL.
- Next steps: search clients by name, and a total of what each client has spent.

## Team
See the `contributions/` folder.
