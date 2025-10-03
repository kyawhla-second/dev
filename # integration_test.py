# integration_test.py
import sys
import os
from invoice_system import Invoice, InvoiceItem
from invoice_printer import InvoicePrinter
import datetime

def test_wifi_printing():
    # Create test invoice
    items = [InvoiceItem("TEST001", "Test Item", 1, 10.00)]
    invoice = Invoice("TEST-001", "Test Customer", "Test Address", 
                     datetime.date.today(), items)
    
    # Print to WiFi printer
    printer = InvoicePrinter(
        connection_type="wifi",
        printer_ip="192.168.1.100"  # Use test printer IP
    )
    
    try:
        result = printer.print_invoice(invoice)
        print(f"WiFi printing test: {'SUCCESS' if result else 'FAILED'}")
    except Exception as e:
        print(f"WiFi printing test FAILED: {str(e)}")

# Add similar tests for Bluetooth