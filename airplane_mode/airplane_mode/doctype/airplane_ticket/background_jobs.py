import frappe

def update_gate_numbers(flight_id, new_gate):
	ticket_names = frappe.get_all("Airplane Ticket", filters={"flight": flight_id}, pluck="name")
	for ticket_name in ticket_names:
		frappe.db.set_value("Airplane Ticket", ticket_name, "boarding_gate", new_gate)
	frappe.db.commit()
	frappe.logger().error(f"Updated gate numbers for {len(ticket_names)} tickets of flight {flight_id}")
