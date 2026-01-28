# Copyright (c) 2026, Hussna and contributors
# For license information, please see license.txt

# import frappe
import frappe
from frappe.website.website_generator import WebsiteGenerator

class Airport(WebsiteGenerator):
    def get_route(self):
        return f'airport/{self.name}'