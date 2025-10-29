# Copyright (c) 2025, Akshat Mourya and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe import _
import random

class AirplaneTicket(Document):
	def validate(self):
		# Logic for validation for tickets more than the capacity of the plane
		airplane = frappe.db.get_value("Airplane Flight", self.flight, "airplane")
		capacity = frappe.db.get_value("Airplane", airplane, "capacity")

		filters = [["flight", "=", self.flight]]
		if self.name:
			filters.append(["name", "!=", self.name])

		existing_tickets_count = frappe.db.count("Airplane Ticket", filters=filters)
		if existing_tickets_count >= capacity:
			frappe.throw(
				f"Cannot create ticket. Flight '{self.flight}' is fully booked!")

		items = self.add_ons
		add_on_map = {}

		for add_on in items:
			add_on_map[add_on.item] = add_on.amount

		unique_items = []
		for item_code, total_amount in add_on_map.items():
			unique_items.append({'item': item_code, 'amount': total_amount})

		self.set("add_ons", unique_items)

		total = self.flight_price + sum(add_on['amount'] for add_on in unique_items)
		self.total_amount = total

	# Logic for preventing the submission of Airplane Ticket if the status is not boarded
	def before_submit(self):
		if self.status != 'Boarded':
			frappe.throw(_("You cannot submit the ticket before boarding. Please change the state to Boarded first!"))

	# Logic for generating random seat number
	def before_insert(self):
		number = random.randint(1, 99)
		letter = random.choice(['A', 'B', 'C', 'D', 'E'])
		self.seat =  f"{number}{letter}"

