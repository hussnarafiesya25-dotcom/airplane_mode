# Copyright (c) 2026, Hussna and contributors
# For license information, please see license.txt

# import frappe
import frappe
from frappe.model.document import Document

class FlightPassenger(Document):
    
    def before_save(self):
        # Automatically set Full Name before saving
        self.full_name = f"{self.first_name or ''} {self.last_name or ''}".strip()





