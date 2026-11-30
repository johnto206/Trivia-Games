from gpiozero import LED, Buzzer
from time import sleep

# These GPIO pins are placeholders until the hardware wiring is confirmed.
led = LED(17)
buzzer = Buzzer(27)

def show_feedback(correct):
    if correct:
        led.on()
        sleep(0.5)
        led.off()
    else:
        buzzer.on()
        sleep(0.3)
        buzzer.off()

def close_hardware():
    led.close()
    buzzer.close()
