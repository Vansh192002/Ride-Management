# Copyright (c) 2025, TS and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class RideBooking(Document):
	def validate(self):
		if self.price_per_km and self.estimated_km:
			self.total_amount = 0
			self.total_amount += self.price_per_km * self.estimated_km
			if self.services:
				for service in self.services:
					self.total_amount += service.amount
    
      
