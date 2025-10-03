import logging

# In printer classes
def connect(self):
    try:
        logging.debug(f"Connecting to printer at {self.ip_address}:{self.port}")
        # Connection code
        logging.debug("Connection successful")
    except Exception as e:
        logging.error(f"Connection failed: {str(e)}")
        raise