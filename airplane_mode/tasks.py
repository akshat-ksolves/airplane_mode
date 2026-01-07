import frappe
from frappe import get_single_value
from frappe.utils import getdate, nowdate, add_days
from datetime import datetime, date


def rent_due_reminder():
	'''For Rent Due Reminder'''
	# Get the current month and year
	is_mail_enabled = get_single_value("Rent Reminder Settings", "enabledisable_rent_reminder")
	if is_mail_enabled:
		current_date = getdate(nowdate())
		current_month = current_date.month
		current_year = current_date.year

		# Get Rent Payment records that are not 'Paid' and have due_date within the current month
		rent_payments = frappe.get_all('Rent Payment',
									   filters={'status': ['!=', 'Paid'],
												'due_date': ['between',
															 [datetime(current_year, current_month,1),
															  add_days(datetime(current_year,current_month + 1, 1),-1)]]},
									   fields=['tenant', 'shop', 'due_date'])
		for payment in rent_payments:
			tenant = frappe.get_doc('Airport Shop Tenant', payment.tenant)
			shop = frappe.get_doc('Airport Shop', payment.shop)
			due_date = payment.due_date

		send_rent_due_email(tenant, shop, due_date)
	else:
		frappe.log("Cannot Send Rent Reminder as it has been disabled !!")


def send_rent_due_email(tenant, shop, rent_due_date):
	subject = f"Rent Due Reminder for Shop {shop.name}"
	message = f"""
    Dear {tenant.name},

    This is a reminder that your rent payment for the shop {shop.name} is due on {rent_due_date}.
    Please ensure that the payment is made on or before the due date to avoid any late fees.

    Thank you for your cooperation.\n\n

    Regards,
    Airport Authority
    """
	frappe.sendmail(
		recipients=[tenant.email],
		subject=subject,
		message=message,
		now=True
	)


def generate_monthly_rent_records():
	"""Generate Rent Payment entries monthly for all occupied Airport Shops"""
	shops = frappe.get_all("Airport Shop", filters={"status": "Occupied"}, fields=["name", "tenant", "rent_amount"])

	for shop in shops:
		shop_name = shop["name"]
		contract = frappe.get_all("Shop Contract", filters={"shop": shop_name, "active": True}, fields=["name", "due_date", "rent_amount"])
		tenant = {shop["tenant"]}
		existing_payment_record = frappe.get_value("Rent Payment", f"Payment-{tenant}-{shop_name}-{contract[0]['due_date']}")
		if existing_payment_record:
			rent_payment = frappe.get_doc({
				"doctype": "Rent Payment",
				"contract": contract[0].name,
				"shop": shop["name"],
				"tenant": tenant,
				"rent_amount": shop["rent_amount"],
				"due_date": date.today().replace(day=contract[0]['due_date']) if contract[0]['due_date'] else date.today(),
				"status": "Pending"
			})
			rent_payment.insert(ignore_permissions=True)
	frappe.db.commit()
