"""Small practice help desk ticket tracker; Python 3.10+."""
import argparse
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL CHECK(length(trim(title)) > 0),
    priority TEXT NOT NULL CHECK(priority IN ('low', 'medium', 'high')),
    status TEXT NOT NULL DEFAULT 'open' CHECK(status IN ('open', 'resolved'))
);
"""

def initialise(db):
    db.execute(SCHEMA)

def add_ticket(db, title, priority="medium"):
    if not title.strip():
        raise ValueError("Title cannot be empty")
    if priority not in {"low", "medium", "high"}:
        raise ValueError("Invalid priority")
    with db:
        return db.execute("INSERT INTO tickets (title, priority) VALUES (?, ?)",
                          (title.strip(), priority)).lastrowid

def list_tickets(db, status=None):
    if status is None:
        return db.execute("SELECT id, title, priority, status FROM tickets ORDER BY id").fetchall()
    return db.execute("SELECT id, title, priority, status FROM tickets WHERE status = ? ORDER BY id",
                      (status,)).fetchall()

def resolve_ticket(db, ticket_id):
    with db:
        return db.execute("UPDATE tickets SET status = 'resolved' WHERE id = ? AND status = 'open'",
                          (ticket_id,)).rowcount == 1

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", default="tickets.db")
    sub = parser.add_subparsers(dest="action", required=True)
    add = sub.add_parser("add")
    add.add_argument("title")
    add.add_argument("--priority", choices=["low", "medium", "high"], default="medium")
    listing = sub.add_parser("list")
    listing.add_argument("--status", choices=["open", "resolved"])
    resolve = sub.add_parser("resolve")
    resolve.add_argument("id", type=int)
    args = parser.parse_args()
    with sqlite3.connect(args.db) as db:
        initialise(db)
        if args.action == "add":
            try:
                print(f"Created ticket #{add_ticket(db, args.title, args.priority)}")
            except ValueError as exc:
                parser.error(str(exc))
        elif args.action == "list":
            rows = list_tickets(db, args.status)
            if not rows:
                print("No tickets.")
            for ticket_id, title, priority, status in rows:
                print(f"#{ticket_id} [{priority}/{status}] {title}")
        elif args.action == "resolve":
            if not resolve_ticket(db, args.id):
                parser.error("Ticket not found or already resolved")
            print(f"Resolved ticket #{args.id}")

if __name__ == "__main__":
    main()
