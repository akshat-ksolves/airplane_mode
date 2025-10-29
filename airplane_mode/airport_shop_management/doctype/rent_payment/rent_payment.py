# Copyright (c) 2025, Akshat Mourya and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document
from datetime import date


class RentPayment(Document):
	def validate(self):
		if self.amount_paid:
			self.payment_date = date.today()
			self.status = "Paid"
