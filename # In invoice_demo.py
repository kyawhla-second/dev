# In invoice_demo.py
def print_with_usb(invoice):
    """Print invoice using USB printer"""
    device_path = "/dev/usb/lp0"  # Example path
    
    invoice_printer = InvoicePrinter(
        connection_type="usb",
        usb_device_path=device_path
    )
    
    try:
        success = invoice_printer.print_invoice(invoice)
        if success:
            print("Invoice printed successfully via USB!")
        return success
    except PrinterConnectionError as e:
        print(f"USB printing error: {str(e)}")
        return False