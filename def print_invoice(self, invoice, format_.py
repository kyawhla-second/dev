def print_invoice(self, invoice, format_type="standard"):
    """
    Print an invoice to the connected printer
    
    Args:
        invoice: The invoice to print
        format_type: Type of formatting
        
    Returns:
        bool: True if printing successful
    """
    formatted_invoice = self.format_invoice(invoice, format_type)
    # Rest of the method remains the same