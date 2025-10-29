# Copyright (c) 2025, Akshat Mourya and contributors
# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator


class AirportShop(WebsiteGenerator):
	def before_insert(self):
		default_rent = frappe.db.get_single_value("Rent Settings", "default_rent_amount_for_shops")

		if not self.rent_amount:
			self.rent_amount = default_rent
