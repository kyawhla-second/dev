# test_connection.py
from wifi_printer import WiFiPrinter

def test_wifi_connection(ip, port=9100):
    printer = WiFiPrinter(ip, port)
    try:
        result = printer.connect()
        print(f"Connection to {ip}:{port}: {'SUCCESS' if result else 'FAILED'}")
        printer.disconnect()
    except Exception as e:
        print(f"Connection to {ip}:{port} FAILED: {str(e)}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        test_wifi_connection(sys.argv[1])
    else:
        print("Usage: python test_connection.py <printer_ip>")