import frappe
import random

def execute():

	"""Populate the 'Seat' field for all existing Airplane Ticket records."""
	tickets = frappe.get_all('Airplane Ticket', filters={'seat': ['is', 'not set']},
							 fields=['name'])
	for ticket in tickets:
		number = random.randint(1, 99)
		letter = random.choice(['A', 'B', 'C', 'D', 'E'])
		seat = f"{number}{letter}"

		frappe.db.set_value('Airplane Ticket', ticket.name, 'seat', seat)
