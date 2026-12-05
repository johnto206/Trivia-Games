from hardware import test_hardware, close_hardware
#testing our hardware to see if it works alongside our code
try:
    test_hardware()
finally:
    close_hardware()
