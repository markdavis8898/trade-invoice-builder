#!/usr/bin/env python3
"""
Commercial Invoice Builder — generates proforma and commercial invoices
for international trade transactions.
"""
import json
from datetime import datetime

class InvoiceBuilder:
    """Generate trade invoices with proper formatting."""
    
    def __init__(self, seller, buyer):
        self.seller = seller
        self.buyer = buyer
        self.items = []
        self.date = datetime.now().strftime("%Y-%m-%d")
    
    def add_item(self, description, quantity, unit_price, currency="USD"):
        self.items.append({
            "description": description,
            "quantity": quantity,
            "unit_price": unit_price,
            "currency": currency,
            "total": round(quantity * unit_price, 2)
        })
    
    def generate(self):
        subtotal = sum(i["total"] for i in self.items)
        return {
            "seller": self.seller,
            "buyer": self.buyer,
            "date": self.date,
            "items": self.items,
            "subtotal": subtotal,
            "currency": self.items[0]["currency"] if self.items else "USD"
        }

if __name__ == "__main__":
    builder = InvoiceBuilder("ExportCorp Ltd", "ImportBuyer GmbH")
    builder.add_item("Widget A", 100, 12.50)
    builder.add_item("Widget B", 50, 8.75)
    invoice = builder.generate()
    print(json.dumps(invoice, indent=2))
    print(f"\nTotal: {invoice['currency']} {invoice['subtotal']:.2f}")
