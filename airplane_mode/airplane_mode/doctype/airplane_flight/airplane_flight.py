# Copyright (c) 2025, Akshat Mourya and contributors
# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator


class AirplaneFlight(WebsiteGenerator):
	def on_submit(self):
		self.status = 'Completed'

	def on_update(self):
		if self.has_value_changed("boarding_gate"):
			frappe.enqueue(
				method="airplane_mode.airplane_mode.doctype.airplane_ticket.background_jobs.update_gate_numbers",
				queue="long",
				flight_id = self.name,
				new_gate = self.boarding_gate,
			)
