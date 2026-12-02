from hardware import test_hardware, close_hardware

try:
    test_hardware()
finally:
    close_hardware()
