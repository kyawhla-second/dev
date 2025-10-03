# In invoice_printer.py
from usb_printer import USBPrinter

class InvoicePrinter:
    def __init__(self, 
                connection_type="wifi",
                printer_ip=None, 
                printer_port=9100,
                bluetooth_mac=None,
                bluetooth_port=1,
                usb_device_path=None):  # Add new parameters
        self.connection_type = connection_type
        self.printer_ip = printer_ip
        self.printer_port = printer_port
        self.bluetooth_mac = bluetooth_mac
        self.bluetooth_port = bluetooth_port
        self.usb_device_path = usb_device_path  # Store new parameter
        
    def print_invoice(self, invoice):
        # Existing code...
        
        elif self.connection_type == "usb":  # Add new condition
            if not self.usb_device_path:
                raise PrinterConnectionError("No USB device path configured")
            
            try:
                with USBPrinter(self.usb_device_path) as printer:
                    printer.print_text(formatted_invoice + "\n\n\n\n\n\n")
                    return True
            except Exception as e:
                raise PrinterConnectionError(f"USB printer error: {str(e)}")