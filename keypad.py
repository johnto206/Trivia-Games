from gpiozero import DigitalOutputDevice, DigitalInputDevice
from time import sleep

# These GPIO pins are placeholders until the keypad wiring is confirmed.
row = DigitalOutputDevice(5, initial_value=True)

columns = [
    DigitalInputDevice(6, pull_up=False),
    DigitalInputDevice(13, pull_up=False),
    DigitalInputDevice(19, pull_up=False),
    DigitalInputDevice(26, pull_up=False)
]

def get_answer():
    while True:
        for i in range(4):
            if columns[i].is_active:
                sleep(0.05)

                if columns[i].is_active:
                    while columns[i].is_active:
                        sleep(0.05)

                    return i

def close_keypad():
    row.close()

    for column in columns:
        column.close()
