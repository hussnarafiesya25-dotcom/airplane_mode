// Copyright (c) 2026, Hussna and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Airplane Ticket", {
// 	refresh(frm) {

// 	},
// });

frappe.ui.form.on('Airplane Ticket', {
    refresh(frm) {
        frm.add_custom_button(__('Assign Seat'), function() {
            frappe.prompt(
                [{fieldname:'seat', fieldtype:'Data', label:'Seat Number', reqd:1}],
                function(values){
                    frm.set_value('seat', values.seat);
                },
                'Assign Seat',
                'Submit'
            );
        });
    }
});

