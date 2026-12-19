import sqlite3
import unittest
from tickets import initialise, add_ticket, list_tickets, resolve_ticket

class TicketTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        initialise(self.db)
        self.addCleanup(self.db.close)

    def test_create_and_list(self):
        ticket_id = add_ticket(self.db, "PC won't boot", "high")
        self.assertEqual(list_tickets(self.db), [(ticket_id, "PC won't boot", "high", "open")])

    def test_resolve_and_filter(self):
        ticket_id = add_ticket(self.db, "Reset password")
        self.assertTrue(resolve_ticket(self.db, ticket_id))
        self.assertFalse(resolve_ticket(self.db, ticket_id))
        self.assertEqual(list_tickets(self.db, "open"), [])
        self.assertEqual(len(list_tickets(self.db, "resolved")), 1)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            add_ticket(self.db, "  ")
        with self.assertRaises(ValueError):
            add_ticket(self.db, "Test", "urgent")

    def test_missing_ticket(self):
        self.assertFalse(resolve_ticket(self.db, 99))

    def test_parameterised_sql(self):
        title = "a'); DROP TABLE tickets; --"
        add_ticket(self.db, title)
        self.assertEqual(list_tickets(self.db)[0][1], title)

if __name__ == "__main__":
    unittest.main()
