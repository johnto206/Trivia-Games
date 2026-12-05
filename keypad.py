from gpiozero import DigitalOutputDevice, DigitalInputDevice
from time import sleep

# Confirmed keypad GPIO pins (BCM numbering). Initializes pin 5 (common pin connected to all devices)
row = DigitalOutputDevice(5, initial_value=True)
#GPIO Pins: 23 for Pin 1(Key 2), 24 for Pin 2(Key 1), 25 for Pin 3(Key 4), 8 for Pin 4(Key 3) 
columns = [
    DigitalInputDevice(24, pull_up=False),
    DigitalInputDevice(23, pull_up=False),
    DigitalInputDevice(8, pull_up=False),
    DigitalInputDevice(25, pull_up=False)
]

#Takes in the user input from the keypad and returns what number is pressed
def get_answer():
    while True:
        for i in range(4):
            if columns[i].is_active:
                sleep(0.05)

                if columns[i].is_active:
                    while columns[i].is_active:
                        sleep(0.05)

                    return i

#turns off keypad and release the GPIO pins that were initialized above
def close_keypad():
    row.close()

    for column in columns:
        column.close()
