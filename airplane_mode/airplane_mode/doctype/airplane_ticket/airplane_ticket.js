// Copyright (c) 2025, Akshat Mourya and contributors
// For license information, please see license.txt

 frappe.ui.form.on("Airplane Ticket", {
 	refresh: function(frm) {
	frm.add_custom_button("Assign Seat", function() {
				frappe.prompt([
					{
						fieldtype: 'Data',
						label: 'Seat Number',
						fieldname: 'seat_number',
						reqd: 1
					}
				],
				function(values) {
					frm.set_value('seat', values.seat_number);
				},
				'Assign Seat Number',
				'Assign'
				);
        }, __("Actions"));
 	},

 	flight_price(frm){
 		frm.trigger("update_total_amount");
 	},

 	update_total_amount(frm){
        let total_amount = 0
		for (let add_on of frm.doc.add_ons){
			total_amount += add_on.amount
		}
		const amount = frm.doc.flight_price + total_amount
		frm.set_value("total_amount", amount)
 	}
 });

frappe.ui.form.on("Airplane Ticket Add-on Item", {
	amount(frm){
		frm.trigger("update_total_amount");
	},
	item(frm) {
        frm.trigger("update_total_amount");
    }
});
