# Copyright (c) 2026, Frappe Technologies and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document
import frappe

class Airports(Document):
    # begin: auto-generated types
    # This code is auto-generated. Do not modify anything in this block.
    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from frappe.types import DF

        airport_name: DF.Data | None
        available_shops: DF.Int
        code: DF.Data | None
        occupied_shops: DF.Int
        total_shops: DF.Int
    # end: auto-generated types

    def update_shop_stats(self):
        """
        Update total, occupied, and available shops for this airport.
        Call this method whenever a Shop linked to this airport is created/updated/deleted.
        """
        total = frappe.db.count("Shop", {"airport": self.name})
        occupied = frappe.db.count("Shop", {"airport": self.name, "status": "Occupied"})
        available = total - occupied

        self.total_shops = total
        self.occupied_shops = occupied
        self.available_shops = available
        self.save()

