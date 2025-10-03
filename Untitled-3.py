def test_wifi_connection():
    """Test WiFi printer connection"""
    printer = WiFiPrinter("192.168.1.100")
    assert printer.connect() == True
    assert printer.connected == True

def test_bluetooth_connection():
    """Test Bluetooth printer connection"""
    printer = BluetoothPrinter("00:11:22:33:44:55")
    assert printer.connect() == True
    assert printer.connected == True