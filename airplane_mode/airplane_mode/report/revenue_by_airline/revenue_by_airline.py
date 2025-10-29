# Copyright (c) 2025, Akshat Mourya and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def execute(filters: dict | None = None):
	columns = get_columns()
	data = get_data()

	total_revenue = sum(row[1] for row in data)
	summary_data = {
		"Total Revenue": total_revenue
	}
	report_summary = get_report_summary(summary_data)

	chart = {
		"data": {
			"labels": [row[0] for row in data],
			"datasets": [{"values": [row[1] for row in data]}]
		},
		"type": "donut"
	}

	return columns, data, _("Total Revenue: {0}".format(round(total_revenue, 2))), chart, report_summary


def get_columns() -> list[dict]:
	return [
		{
			"label": _("Airline"),
			"fieldname": "airline",
			"fieldtype": "Link",
			"options": "Airline",
		},
		{
			"label": _("Revenue"),
			"fieldname": "revenue",
			"fieldtype": "Currency",
		},
	]


def get_data() -> list[list]:
	airline_revenue = {}

	airlines = frappe.get_all("Airline", fields=["name"])

	for airline in airlines:
		airline_name = airline.name
		airline_revenue[airline_name] = 0

		airplanes = frappe.get_all("Airplane", fields=["name"], filters={"airline": airline_name})
		airplane_names = [a["name"] for a in airplanes]

		flights = frappe.get_all("Airplane Flight", fields=["name"], filters={"airplane": ["in", airplane_names]})
		flight_names = [f["name"] for f in flights]

		tickets = frappe.get_all(
			"Airplane Ticket", fields=["total_price"],
			filters={"flight": ["in", flight_names], "docstatus": 1}
		)

		airline_revenue[airline_name] += sum(ticket["total_price"] for ticket in tickets)

	data = [[airline, round(revenue, 2)] for airline, revenue in airline_revenue.items()]
	data.append(["Total", round(sum(row[1] for row in data), 2)])

	return data

def get_report_summary(summary_data):
	report_summary = []

	for label, value in summary_data.items():
		report_summary.append({"value": value, "label": label, "datatype": "Currency"})

	return report_summary
