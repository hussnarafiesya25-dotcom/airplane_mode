# Copyright (c) 2026, Hussna and contributors
# For license information, please see license.txt

# import frappe
import frappe

def update_airport_stats(doc, method):
    """
    Update total, occupied, and available shops for an Airports DocType
    """
    if not doc.airport:
        return

    total = frappe.db.count("Shop", {"airport": doc.airport})
    occupied = frappe.db.count("Shop", {"airport": doc.airport, "status": "Occupied"})
    available = total - occupied

    frappe.db.set_value("Airports", doc.airport, "total_shops", total)
    frappe.db.set_value("Airports", doc.airport, "shops_occupied", occupied)
    frappe.db.set_value("Airports", doc.airport, "shops_available", available)

