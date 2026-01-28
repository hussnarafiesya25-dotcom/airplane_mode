# Copyright (c) 2026, Hussna and contributors
# For license information, please see license.txt

# import frappe
import frappe
from frappe.model.document import Document
import random

class AirplaneTicket(Document):

    def before_insert(self):
        # 1. Assign random seat
        self.seat = f"{random.randint(1, 99)}{random.choice('ABCDE')}"


    def validate(self):
        # Calculate total amount
        total_addon = sum(item.amount for item in self.add_ons)
        self.total_amount = (self.flight_price or 0) + total_addon

        # Remove duplicate add-ons
        seen = set()
        unique_items = []
        for item in self.add_ons:
            if item.item not in seen:
                seen.add(item.item)
                unique_items.append(item)
        self.set("add_ons", unique_items)

    def before_submit(self):
        # Prevent submission unless boarded
        if self.status != "Boarded":
            frappe.throw("Cannot submit Airplane Ticket unless status is Boarded.")

