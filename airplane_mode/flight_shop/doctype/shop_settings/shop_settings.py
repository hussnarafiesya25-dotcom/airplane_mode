# Copyright (c) 2026, Frappe Technologies and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document
import frappe

class ShopSettings(Document):
    # begin: auto-generated types
    # This code is auto-generated. Do not modify anything in this block.

    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from frappe.types import DF

        default_rent_amount: DF.Currency
        enable_rent_reminder: DF.Check
    # end: auto-generated types

    @staticmethod
    def get_default_rent():
        """
        Return the default rent amount from Shop Settings
        """
        settings = frappe.get_single("Shop Settings")
        return settings.default_rent_amount

    @staticmethod
    def is_rent_reminder_enabled():
        """
        Return True if rent reminder is enabled
        """
        settings = frappe.get_single("Shop Settings")
        return settings.enable_rent_reminder

