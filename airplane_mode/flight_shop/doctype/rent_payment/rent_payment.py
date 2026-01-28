# Copyright (c) 2026, Frappe Technologies and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class RentPayment(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		amount: DF.Currency
		month: DF.Literal["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
		payment_date: DF.Date | None
		shop: DF.Link | None
		shop_name: DF.Data | None
		tenant: DF.Link | None
		tenant_name: DF.Data | None
		year: DF.Int
	# end: auto-generated types
	pass
