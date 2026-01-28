# Copyright (c) 2026, Frappe Technologies and contributors
# For license information, please see license.txt

# import frappe
from frappe.website.website_generator import WebsiteGenerator


class Shop(WebsiteGenerator):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		airport: DF.Link | None
		airport_name: DF.Data | None
		location: DF.Data | None
		shop_name: DF.Data
		shop_number: DF.Data | None
		shop_type: DF.Literal["Stall", "Walk-through", "Normal"]
		status: DF.Literal["Available", "Occupied"]
	# end: auto-generated types
	pass