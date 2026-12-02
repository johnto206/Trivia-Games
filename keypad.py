from gpiozero import DigitalOutputDevice, DigitalInputDevice
from time import sleep

# Confirmed keypad GPIO pins (BCM numbering).
row = DigitalOutputDevice(5, initial_value=True)

columns = [
    DigitalInputDevice(24, pull_up=False),
    DigitalInputDevice(23, pull_up=False),
    DigitalInputDevice(8, pull_up=False),
    DigitalInputDevice(25, pull_up=False)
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
