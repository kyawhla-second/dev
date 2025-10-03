try:
    printer.connect()
except PrinterConnectionError:
    # Handle connection failure
except PrinterTimeoutError:
    # Handle timeout
except NetworkError:
    # Handle network issues