# test_printers.py
import unittest
from unittest.mock import patch, MagicMock
from wifi_printer import WiFiPrinter
from bluetooth_printer import BluetoothPrinter

class TestWiFiPrinter(unittest.TestCase):
    @patch('socket.socket')
    def test_connect_success(self, mock_socket):
        # Setup mock
        mock_socket_instance = MagicMock()
        mock_socket.return_value = mock_socket_instance
        
        # Test connection
        printer = WiFiPrinter("192.168.1.100")
        result = printer.connect()
        
        # Assertions
        self.assertTrue(result)
        self.assertTrue(printer.connected)
        mock_socket_instance.connect.assert_called_once_with(("192.168.1.100", 9100))
        
    # Add more tests...

class TestBluetoothPrinter(unittest.TestCase):
    # Similar tests for Bluetooth printer
    pass